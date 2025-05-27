
<!-- no toc -->
# <img src="./readme_img/favicon.png" alt="logo" width="100" style="vertical-align: middle;" /> <span style="font-size: 2.5rem; vertical-align: middle;">청정구역</span>

청년을 위한 정책, 금융 정보, 커뮤니티 서비스를 통합한 웹 플랫폼입니다.  
Vue 3와 Django를 기반으로 제작되었으며, 실제 외부 API와 챗봇 기능을 통합하여 실질적인 금융/정책 정보를 제공합니다.

---
<!-- no toc -->
### 목차

1. [팀원 정보 및 업무 분담 내역](#팀원-정보-및-업무-분담-내역)
2. [프로젝트 기술 정보](#프로젝트-기술-정보)
3. [디자인 목업 및 데이터 베이스 모델링(ERD)](#디자인-목업-및-데이터-베이스-모델링erd)
4. [정책 추천 알고리즘에 대한 기술적 설명](#정책-추천-알고리즘에-대한-기술적-설명)
5. [서비스 대표 기능들에 대한 설명](#서비스-대표-기능들에-대한-설명)
6. 
7. 

<br>

## 팀원 정보 및 업무 분담 내역
- 프로젝트 기간 : 2025/5/22 ~ 2025/5/27 (약 6일)
- 
|이름|역할 및 구현 기능|
|---|---|
|오승연 (팀장) |FullStack -  |
|김재희 (팀원) |Fullstack -  |

<br>

## 프로젝트 기술 정보
<!-- no toc -->
### 💻 Frontend
- JavaScript                    - Language
- Vue 3
- Vue Router                    - 페이지 라우팅
- Pinia                         - 상태관리
- Pinia Plugin Persisted State  - 로컬스토리지 상태 유지
- Axios                         - 비동기 HTTP 통신
- Vite                          - 고속 빌드/개발 서버
- Vite Plugin Vue / Devtools
<!-- no toc -->
### 🖥 Backend
- Python                        - Language
- Django 4.2
- Django REST Framework         - API 구축
- Django 기본 인증                -  TokenAuthentication 기반 커스텀
- drf-yasg                      - Swagger 기반 API 문서 자동화
- django-cors-headers           - CORS 정책 설정
- django-environ                - `.env` 기반 환경설정 관리
<!-- no toc -->
### 🧪 기타
- requests / PyYAML

<!-- no toc -->
### 🌐 사용된 외부 API

| API 이름                | 설명                                 | 환경변수 키           |
|-------------------------|--------------------------------------|------------------------|
| 금융감독원 예금/적금 API | 금융 상품(정기예금, 적금 등) 정보 제공 | `FINANCE_API_KEY`      |
| 한국수출입은행 환율 API  | 실시간 환율 정보 조회                 | `EXCHANGE_API_KEY`     |
| 청년정책 API             | 청년 대상 정책 정보 검색              | `POLICY_API_KEY`       |
| YouTube 검색 API        | 영상 콘텐츠 검색 및 출력              | `YOUTUBE_API_KEY`      |
| OpenAI GPT API          | 챗봇 응답 생성                        | `CHATBOT_API_KEY`      |
<!-- no toc -->
### ⚙️ 로컬 실행 방법
<!-- no toc -->
#### 🔹 Frontend (Vue 3)
```bash
cd front
npm install
npm run dev
```
<!-- no toc -->
#### 🔹 Backend (Django)
```bash
cd back
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py fetch_policies # policy data crawling + normalization
python manage.py runserver
```
<!-- no toc -->
### 📁 프로젝트 구조
<details>
<summary>프로젝트 구조 트리</summary>

<pre>
project/
├── back/                       # Django Backend
│   ├── accounts/               # 회원가입 및 사용자 인증 처리
│   ├── articles/               # 커뮤니티 데이터 처리
│   ├── chatbot/                # 챗봇 대화 및 추천 시스템
│   ├── finances/               # 금융 상품 데이터 처리
│   ├── policies/               # 정책 데이터 처리
│   ├── finproject/             # 프로젝트 루트
│   ├── settings.py             # 기타 설정 파일
│   └── manage.py
│
├── front/                      # Vue 3 Frontend
│   ├── public/                 # 정적 자산
│   ├── src/
│   │   ├── components/         # UI 컴포넌트
│   │   ├── router/             # Vue Router 설정
│   │   ├── stores/             # Pinia 상태 관리 모듈
│   │   ├── views/
│   │   │   ├── Chatbot/        # 챗봇 UI 및 프로필
│   │   │   ├── Community/      # 게시글 생성/조회/수정/상세 페이지
│   │   │   ├── Policy/         # 정책 관련 페이지 및 하위 금융 상품
│   │   │   │   ├── Finance/    # 예금, 적금, 환율 등 금융 정보
│   │   │   └── UserPage/       # 로그인, 회원가입, 마이페이지 관련
│   │   ├── App.vue             # 루트 컴포넌트
│   │   └── main.js
│
├── .env.example                # 환경 변수 예시 파일
└── README.md                   # 프로젝트 설명 문서
</pre>

</details>
<br>

## 디자인 목업 및 데이터 베이스 모델링(ERD)
<!-- no toc -->
### 🎨 디자인 목업
<img src="./readme_img/figma.png" alt="figma" style="vertical-align: middle;" />

<!-- no toc -->
### 📊 ERD
[**ERD dbdiagram.io Link**](https://dbdiagram.io/d/청정구역-ERD-683480c96980ade2eb720192)
<img src="./readme_img/erd.png" alt="figma" style="vertical-align: middle;" />

<!-- no toc -->
### API 명세서

<details>
<summary>accounts 명세서</summary>
<img src="./readme_img/accounts_api.png" alt="figma" style="vertical-align: middle;" />
</details>

<br>

<details>
<summary>chatbot 명세서</summary>
<img src="./readme_img/chatbot_api.png" alt="figma" style="vertical-align: middle;" />
</details>

<br>

<details>
<summary>community 명세서</summary>
<img src="./readme_img/community_api.png" alt="figma" style="vertical-align: middle;" />
</details>

<br>

<details>
<summary>finances 명세서</summary>
<img src="./readme_img/finances_api.png" alt="figma" style="vertical-align: middle;" />
</details>

<br>

<details>
<summary>policy 명세서</summary>
<img src="./readme_img/policy_api.png" alt="figma" style="vertical-align: middle;" />
</details>

## 정책 추천 알고리즘에 대한 기술적 설명
사용자 신상정보 기반 정책 필터링(DB 쿼리)과 GPT의 자연어 분기(정책 추천 vs 일반 대화)를 결합합니다.
정책 추천의 정밀도는 DB의 코드값 매칭(AND/OR 조합)과 금리혜택 우선 순위, 그리고 GPT의 대화 의도 분류에 의해 결정됩니다.

1. 사용자 프로필 정보 확인 및 검증
  - 로그인한 사용자의 신상정보(나이, 지역, 학력, 취업상태, 결혼상태)를 가져옵니다.
  - 프로필이 없거나 필수 정보가 모두 입력되지 않은 경우, 정책 추천을 진행하지 않고 정보 입력을 유도합니다.

2. 정책 추천을 위한 조건 필터링
  - 정책 추천은 다음과 같은 OR/AND 조건으로 필터링됩니다.
    - 사용자의 학력 코드 또는 '전체 학력'(SCHOOL_ANY)
    - 사용자의 직업 코드 또는 '전체 직업'(JOB_ANY)
    - 사용자의 결혼상태 코드 또는 '전체 결혼상태'(MARRIAGE_ANY)
    - 이 조건을 Q 객체로 조합하여, 사용자에게 적용 가능한 정책만 필터링합니다.

3. 금리혜택 정책 우선 추천
  - 정책 중 plcyKywdNm(정책 키워드명)에 "금리혜택"이 포함된 정책을 우선적으로 추천합니다.
  - 금리혜택 정책이 없으면, 기타 정책을 추천 대상으로 합니다.

4. 추천 정책 후보 선정 
  - 필터링한 정책 중, 금리혜택 정책 2개를 우선 추천합니다.
  - 부족할 경우 기타 정책에서 최대 2개까지 보충합니다.
  - 정책명만 리스트로 추출하여 응답에 포함시킵니다.

5. 시스템 프롬프트 및 GPT 분기
  - 시스템 프롬프트에 사용자 프로필과 정책 추천 가능 여부를 요약해서 사용자의 입력 메시지와 함께 GPT에게 전달합니다.
  - 추천이 필요한 상황인지(예: "내게 맞는 정책 알려줘") 판단하도록 합니다.
  - GPT의 응답은 반드시 { "is_recommend": true/false, "text": "..." }의 JSON 형식이 되도록 강제합니다.

6. 최종 응답 분기 및 반환
  - is_recommend: true로 판단하고, 실제 추천 정책이 존재하면 추천 정책명 리스트와 GPT 보조 설명을 함께 반환합니다.
  - is_recommend: false로 판단한다면 일반 대화 응답으로 반환합니다.

## 서비스 대표 기능들에 대한 설명

### 1. 메인페이지

  - 비로그인 상태
    <img src="./readme_img/mainpage/unloginmain_widechatbot.png" alt="unlogin" style="vertical-align: middle;" />

  - 로그인 상태
    <img src="./readme_img/mainpage/login_mainpage.png" alt="login_mainpage" style="vertical-align: middle;" />

### 2. 회원가입/로그인

  - 회원가입
    <img src="./readme_img/authpage/signup_wo_navbar.png" alt="signupw/onavbar" style="vertical-align: middle;" />

  - 로그인
    <img src="./readme_img/authpage/login.png" alt="signup" style="vertical-align: middle;" />

### 3. 마이페이지

  - 회원정보수정
    <img src="./readme_img/mypage/mypage_updateuserinfo.png" alt="updateuserinfo" style="vertical-align: middle;" />

  - 비밀번호 수정
    <img src="./readme_img/mypage/password_update.png" alt="pwupdate" style="vertical-align: middle;" />

  - 스크랩 한 정책
    <img src="./readme_img/mypage/mypage_scrappedpolicy.png" alt="scrappedpolicy" style="vertical-align: middle;" />

  - 스크랩 한 게시글
    <img src="./readme_img/mypage/mypage_scrappedarticle.png" alt="scrappedarticle" style="vertical-align: middle;" />

### 4. 청년정책

- 우대 금융 정책
    <img src="./readme_img/policy/policymain.png" alt="plcymain" style="vertical-align: middle;" />

  - 금융 정보
    - 실시간 정보 요청에 따른 로딩 시간 소요
    - 스피너 추가로 유저 경험 보완
    <img src="./readme_img/policy/deposit_loading.png" alt="depositloading" style="vertical-align: middle;" />

  - 예/적금 정보

    - 예금
      <img src="./readme_img/policy/depositlist.png" alt="depolistlist" style="vertical-align: middle;" />    

      <img src="./readme_img/policy/deposit_detail.png" alt="depositdetail" style="vertical-align: middle;" />

    - 적금
        <img src="./readme_img/policy/saving_detail.png" alt="savingdetail1" style="vertical-align: middle;" />    

        <img src="./readme_img/policy/saving_detail2.png" alt="savingdetail2" style="vertical-align: middle;" />

  - 관심 종목 검색
    - 카드 클릭 시 원본 영상 링크로 연결
    <img src="./readme_img/policy/stockinfo.png" alt="stockinfo" style="vertical-align: middle;" />

- 청년 취업 정책
  <img src="./readme_img/policy/jobpolicymain.png" alt="jobplcymain" style="vertical-align: middle;" />

- 청년 해외 정책
  <img src="./readme_img/policy/globalpolicymain.png" alt="globalplcymain" style="vertical-align: middle;" />

  - 환율 계산기
    <img src="./readme_img/policy/exchangecalculator.png" alt="exchange" style="vertical-align: middle;" />
  
    <img src="./readme_img/policy/exchangecal_detail1.png" alt="exchangecal1" style="vertical-align: middle;" />
  
    <img src="./readme_img/policy/exchangecal_detail2.png" alt="exchangecal2" style="vertical-align: middle;" />

### 5. 청년 센터 검색

  - 현재 위치정보 기반 가까운 거리순으로 출력
  <img src="./readme_img/centersearch/centersearch_main.png" alt="centersearch" style="vertical-align: middle;" />   

  <img src="./readme_img/centersearch/centersearch_example2.png" alt="center2" style="vertical-align: middle;" />

### 6. 커뮤니티

  - 메인 페이지
    <img src="./readme_img/article/communitymain.png" alt="communitymain" style="vertical-align: middle;" /> 

  - 게시글 작성
    <img src="./readme_img/article/create_article.png" alt="createarticle" style="vertical-align: middle;" /> 

  - 게시글 수정/삭제
    <img src="./readme_img/article/my_article_update_delete.png" alt="centersearch" style="vertical-align: middle;" /> 

  - 게시글 수정
    <img src="./readme_img/article/article_update.png" alt="updatearticle" style="vertical-align: middle;" /> 

  - 댓글 작성
    <img src="./readme_img/article/article_comment.png" alt="articlecomment" style="vertical-align: middle;" /> 

  - 스크랩
    <img src="./readme_img/mypage/scrapped_article_detail.png" alt="scrappedarticle" style="vertical-align: middle;" /> 
  
    <img src="./readme_img/mypage/scrapped_policy_detail.png" alt="scrappedpolicy" style="vertical-align: middle;" /> 