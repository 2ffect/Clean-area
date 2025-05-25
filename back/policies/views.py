from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
import json
import requests
from rest_framework import status
from .models import SchoolCode, JobCode, MaritalStatusCode, Policy, Region
from .serializers import PolicySerializer
# Create your views here.
SCHOOL_CD_MAP = {
    "0049001": "고졸 미만",
    "0049002": "고교 재학",
    "0049003": "고졸 예정",
    "0049004": "고교 졸업",
    "0049005": "대학 재학",
    "0049006": "대졸 예정",
    "0049007": "대학 졸업",
    "0049008": "석·박사",
    "0049009": "기타",
    "0049010": "제한없음",
}

JOB_CD_MAP = {
    "0013001": "재직자",
    "0013002": "자영업자",
    "0013003": "미취업자",
    "0013004": "프리랜서",
    "0013005": "일용근로자",
    "0013006": "(예비)창업자",
    "0013007": "단기근로자",
    "0013008": "영농종사자",
    "0013009": "기타",
    "0013010": "제한없음",
}

MRG_STTS_CD_MAP = {
    "0055001": "기혼",
    "0055002": "미혼",
    "0055003": "제한없음",
}

REGION_MAP = {
    '11': '서울특별시',
    '26': '부산광역시',
    '27': '대구광역시',
    '28': '인천광역시',
    '29': '광주광역시',
    '30': '대전광역시',
    '31': '울산광역시',
    '36': '세종특별자치시',
    '41': '경기도',
    '51': '강원도',
    '43': '충청북도',
    '44': '충청남도',
    '52': '전라북도',
    '46': '전라남도',
    '47': '경상북도',
    '48': '경상남도',
    '50': '제주특별자치도',
}

KEYWORD_MAP = {
    'finance': '금리',
    'global': '해외',
    'job': '취업',
}

# 외부 api요청 -> 데이터 가져오기
def fetch_policy_data(keyword):
    url = "https://www.youthcenter.go.kr/go/ythip/getPlcy"
    params = {
        'apiKeyNm': settings.POLICY_API_KEY,
        'plcyKywdNm': keyword,
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print(f'API 호출 실패 ({keyword})')
        return None

# 여러 키워드 한번에 요청
def fetch_all_keywords():
    keyword_list = ['금리', '해외', '취업']
    all_policies = []

    for kw in keyword_list:
        res = fetch_policy_data(kw)
        if res:
            all_policies.extend(res.get('result', {}).get('youthPolicyList', []))

    return all_policies

def get_or_create_code(model, code, name):
    return model.objects.get_or_create(code=code, defaults={"name": name})[0]

# # 키워드 세개에 대해서 한번에 정책 DB에 저장
# @api_view(['POST'])
# def save_policies(request):
#     policies = fetch_all_keywords()

#     if not policies:
#         return JsonResponse({'error': '정책 API 응답 실패'}, status=500)

#     for p in policies:
#         school_code = p.get('schoolCd')
#         job_code = p.get('jobCd')
#         mrg_code = p.get('mrgSttsCd')

#         school_obj = get_or_create_code(SchoolCode, school_code, SCHOOL_CD_MAP.get(school_code, '기타'))
#         job_obj = get_or_create_code(JobCode, job_code, JOB_CD_MAP.get(job_code, '기타'))
#         mrg_obj = get_or_create_code(MaritalStatusCode, mrg_code, MRG_STTS_CD_MAP.get(mrg_code, '제한없음'))

#         # 중복 저장 방지 (plcyNo 기준)
#         policy, created = Policy.objects.get_or_create(
#             plcyNo=p.get('plcyNo'),
#             defaults={
#                 'plcyNm': p.get('plcyNm'),
#                 'plcyKywdNm': p.get('plcyKywdNm', ''),
#                 'plcyExplnCn': p.get('plcyExplnCn', ''),
#                 'plcySprtCn': p.get('plcySprtCn', ''),
#                 'aplyYmD': p.get('aplyYmd', ''),
#                 'schoolCd': school_obj,
#                 'jobCd': job_obj,
#                 'mrgSttsCd': mrg_obj,
#             }
#         )

#         if created:
#             zip_codes = p.get('zipCd', '')
#             seen_regions = set()
#             for code in zip_codes.split(','):
#                 prefix = code.strip()[:2]
#                 region_name = REGION_MAP.get(prefix)
#                 if region_name and region_name not in seen_regions:
#                     region_obj, _ = Region.objects.get_or_create(name=region_name)
#                     policy.regions.add(region_obj)
#                     seen_regions.add(region_name)

#     return JsonResponse({'message': '정책 저장 완료'}, status=201)


# 키워드 별로 필터링해서 조회
@api_view(['GET'])
def filter_policies(request, keyword):
    keyword = KEYWORD_MAP.get(keyword.strip().lower())
    filtered = Policy.objects.filter(plcyKywdNm__icontains=keyword)
    serializer = PolicySerializer(filtered, many=True)
    return Response(serializer.data)

# 단일 정책 조회
@api_view(['GET'])
def policy_detail(request, policy_id):
    policy = Policy.objects.get(id=policy_id)
    serializer = PolicySerializer(policy)
    return Response(serializer.data, status=status.HTTP_200_OK)
