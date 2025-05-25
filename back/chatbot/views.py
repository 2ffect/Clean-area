from django.conf import settings
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from openai import OpenAI
from django.db.models import Q
import json 

from policies.models import Policy, SchoolCode, JobCode, MaritalStatusCode, Region

from .models import ChatLog, UserProfileData
from .prompt import CHATBOT_PROMPT

client = OpenAI(api_key=settings.CHATBOT_API_KEY)

# 신상정보 저장 API
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def save_profile(request):
    user = request.user
    data = request.data

    profile, _ = UserProfileData.objects.get_or_create(user=user)
    profile.age = data.get('age')
    profile.region = data.get('region')
    profile.education = data.get('education')
    profile.employment_status = data.get('employment_status')
    profile.marital_status = data.get('marital_status')
    profile.save()

    return Response({'message': '신상정보가 저장되었습니다.'}, status=status.HTTP_200_OK)

# 챗봇 메인 API
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def chatbot(request):
    user = request.user
    messages = request.data.get('messages', [])

    # 사용자 프로필 확인
    try:
        profile = UserProfileData.objects.get(user=user)
    except UserProfileData.DoesNotExist:
        return Response({'error': '신상정보가 등록되지 않았습니다. 먼저 입력해주세요.'}, status=status.HTTP_400_BAD_REQUEST)

    if not profile.is_complete():
        return Response({'error': '신상정보가 완전하지 않습니다. 나이, 지역, 학력, 취업상태, 결혼상태를 모두 입력해주세요.'}, status=status.HTTP_400_BAD_REQUEST)

    # 최근 메시지 저장
    filtered_messages = []
    for msg in messages:
      if msg.get("role") in ["user", "assistant"]:
        content = msg.get("content")
        if not content:
            continue  # content가 None이거나 빈 문자열이면 건너뜀
        if isinstance(content, dict):
            content = json.dumps(content, ensure_ascii=False)
        filtered_messages.append({"role": msg["role"], "content": content})
    user_input = filtered_messages[-1]['content']

    ChatLog.objects.create(user=user, role='user', message=user_input)

    content = msg.get("content")
    if msg["role"] == "assistant" and content:
        ChatLog.objects.create(user=user, role='assistant', message=content)

    # 15개 초과 로그 삭제
    excess = ChatLog.objects.filter(user=user).order_by('created_at')
    if excess.count() > 15:
        to_delete_ids = excess[:excess.count() - 15].values_list('id', flat=True)
        ChatLog.objects.filter(id__in=to_delete_ids).delete()

    # 코드값 -> 사람이 읽을 수 있는 값으로 fallback 조회
    # 정확히 일치하는지 조회
    region_obj = Region.objects.filter(name=profile.region).first()
    region_display = region_obj.name if region_obj else "미입력"

    education_obj = SchoolCode.objects.filter(code=profile.education).first()
    education_display = education_obj.name if education_obj else "미입력"

    job_obj = JobCode.objects.filter(code=profile.employment_status).first()
    job_display = job_obj.name if job_obj else "미입력"

    marital_obj = MaritalStatusCode.objects.filter(code=profile.marital_status).first()
    marital_display = marital_obj.name if marital_obj else "미입력"

    # 시스템 프롬프트 구성 (GPT에게 JSON 형태로 판단 요청)
    profile_prompt = f"""
      당신은 사용자 맞춤형 정책 추천 챗봇입니다.
      사용자의 정보를 참고하여 응답을 생성하세요.

      사용자 정보:
      - 나이: {profile.age}
      - 지역: {region_display}
      - 학력: {education_display}
      - 취업상태: {job_display}
      - 결혼여부: {marital_display}

      [응답 규칙]
      당신의 응답은 다음 JSON 형식으로 구성되어야 합니다:

      {{
        "is_recommend": true 또는 false, // 정책 추천인지 여부
        "text": "실제 사용자에게 보여줄 응답 텍스트"
      }}

      만약 정책을 추천하는 내용이라면 "is_recommend"를 true로 설정하고,
      일반 대화(예: 인사, 잡담 등)이라면 false로 설정하세요.

      반드시 JSON 형식만 출력하세요. 설명은 붙이지 마세요.
    """

    # GPT 응답 요청
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": profile_prompt},
        ] + filtered_messages
    )

    # 응답 파싱
    gpt_raw = response.choices[0].message.content
    try:
        parsed = json.loads(gpt_raw)
        is_recommend = parsed.get("is_recommend", False)
        text = parsed.get("text", "")
    except Exception:
        # JSON 파싱 실패 시 fallback
        is_recommend = False
        text = gpt_raw

    # 응답 로그 저장
    ChatLog.objects.create(user=user, role='assistant', message=text)

    # GPT의 응답에서 의미 분석 후 조건 분기

    if is_recommend:
        # DB 기반 정책 추천 필터링
        db_policies = Policy.objects.filter(
            schoolCd=profile.education,
            jobCd=profile.employment_status,
            mrgSttsCd=profile.marital_status,
            regions__name=profile.region
        ).values_list('plcyNm', flat=True)[:3]

        return Response({
            "type": "recommend",
            "reply": {
                "db_policies": list(db_policies),
                "gpt_supplement": text
            }
        }, status=status.HTTP_200_OK)

    return Response({
        "type": "text",
        "reply": text
    }, status=status.HTTP_200_OK)
