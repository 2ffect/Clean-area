<template>
  <div class="main-container">
    <!-- 상단-->
    <div class="top-section">
      <!-- 챗봇 -->
      <div class="chatbot-box">
        <h2><span class="highlight">청년정책</span>, 챗봇으로 쉽게 찾아보세요!</h2>
        <p class="subtitle">청년 우대 금융 상품, 청년 취업 정책, 청년 해외 정책 등 키워드로 찾아보아요.</p>
        <div class="chatbot-content">
          <div class="left-panel">
            <h3>새롭게 찾아온 챗봇에게 물어보세요!</h3>
            <br>
            <div class="button-grid">
              <router-link to="" class="chat-button blue">💬 챗봇 바로가기</router-link>
            </div>
          </div>
          <div class="right-panel">
            <img src="#" alt="챗봇 캐릭터" class="bot-image" />
          </div>
        </div>
      </div>
      <!-- 로그인/프로필 -->
      <div class="login-box">
        <div class="login-profile">
          <div v-if="accountStore.isLogin">
            <span class="links">
              <RouterLink :to="{ name: 'user_info' }">마이페이지</RouterLink> |
              <RouterLink :to="{ name: 'policy_scrap' }">스크랩 한 정책</RouterLink> |
              <RouterLink :to="{ name: 'article_scrap' }">스크랩 한 게시글</RouterLink>
            </span>
          </div>
          <div v-else>
            <p class="login-text">로그인 하시고 맞춤 정책정보 확인해보세요.</p>
            <RouterLink :to="{ name: 'login' }"><button class="login-button">로그인</button></RouterLink>
            <div class="login-links"><RouterLink :to="{ name: 'signup' }">회원가입</RouterLink></div>
          </div>
        </div>
      </div>
    </div>

    <!-- 하단 -->
    <div class="bottom-section">
      <!-- 정책 -->
      <div class="preview-box">
        <h3>📌 정책 모아보기</h3>
        <ul class="preview-list">
          <!-- <li v-for="policy in recentPolicies" :key="policy.id">{{ policy.title }}</li> -->
        </ul>
        <RouterLink :to="{ name: 'policy' }">
          <button class="preview-button">정책 바로가기</button>
        </RouterLink>
      </div>
      <!-- 게시글 -->
      <div class="preview-box">
        <h3>📰 게시글 모아보기</h3>
        <ul class="preview-list">
          <!-- <li v-for="article in recentArticles" :key="article.id">{{ article.title }}</li> -->
        </ul>
        <RouterLink :to="{ name: 'community' }">
          <button class="preview-button">게시판 바로가기</button>
        </RouterLink>
      </div>
    </div>
  </div>
</template>




<script setup>
  import { watch } from 'vue'
  import { RouterView, RouterLink, useRoute, useRouter } from 'vue-router'
  import { useAccountStore } from '@/stores/accounts.js'
  const accountStore = useAccountStore()

  // route.query.login_required 변경을 감시
  watch(
    () => accountStore.mustLoginRedirect,
    (val) => {
      if (val) {
        alert('로그인해야 이용 가능합니다.')
        accountStore.setMustLoginRedirect(false) // 다시 false로 초기화
      }
    },
    { immediate: true }
  )
  const route = useRoute()
  const router = useRouter()
  
  const logout = function(){
    accountStore.logOut()
  }

  const userinfo = function(){
    accountStore.getUserInfo()
  }


</script>

<style scoped>
/* 전체 레이아웃: 상단 2열 + 하단 2열 */
.main-container {
  display: flex;
  flex-direction: column;
  gap: 40px;
  padding: 40px;
  background-color: #f9f9f9;
  font-family: 'Pretendard', sans-serif;
  max-width: 1280px;
  margin: 0 auto;
}

/* 상단: 챗봇 + 로그인 */
.top-section {
  display: flex;
  justify-content: space-between;
  gap: 24px;
}

/* 하단: 정책 + 게시글 */
.bottom-section {
  display: flex;
  justify-content: space-between;
  gap: 24px;
}

/* 공통 박스 스타일 (로그인 / 정책 / 게시글) */
.box {
  flex: 1;
  background-color: white;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);
  padding: 24px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

/* 챗봇 박스는 따로 유지 */
.chatbot-box {
  flex: 2;
  background-color: white;
  padding: 24px;
}

.highlight {
  color: #0064ff;
}

.subtitle {
  font-size: 14px;
  color: #666;
  margin-bottom: 20px;
}

.chatbot-content {
  display: flex;
  background: #e6f0ff;
  border-radius: 12px;
  padding: 24px;
  align-items: center;
}

.left-panel {
  flex: 1;
}

.left-panel h3 {
  font-size: 16px;
  margin-bottom: 16px;
}

.button-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.chat-button {
  background: white;
  border: none;
  border-radius: 24px;
  padding: 10px 16px;
  font-size: 14px;
  cursor: pointer;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);
  display: inline-flex;
  align-items: center;
  gap: 8px;
  text-decoration: none;
  color: #333;
}

.chat-button.blue {
  background-color: #0064ff;
  color: white;
}

.right-panel {
  flex: 0.6;
  display: flex;
  justify-content: center;
}

.bot-image {
  width: 120px;
}

/* ▶ 로그인 박스 */
.login-box {
  flex: 1;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);
  padding: 24px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  min-height: 300px;
  text-align: center;
}

.login-text {
  font-size: 14px;
  margin: 12px 0;
  color: #333;
}

.login-button {
  display: inline-block;
  background-color: #003366;
  color: white;
  padding: 10px 20px;
  border-radius: 8px;
  margin: 12px 0;
  text-decoration: none;
}

.links {
  display: flex;
  justify-content: center;
  gap: 12px;
  font-size: 12px;
}

.links a {
  color: #333;
  text-decoration: none;
}

/* 정책 / 게시글 공통 박스 */
.preview-box {
  flex: 1;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);
  padding: 24px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.preview-box h3 {
  font-size: 16px;
  margin-bottom: 12px;
}

.preview-list {
  list-style: none;
  padding-left: 0;
  margin-bottom: 12px;
}

.preview-list li {
  font-size: 14px;
  margin-bottom: 6px;
  color: #333;
}

.preview-button {
  background-color: #0064ff;
  color: white;
  border: none;
  padding: 10px 16px;
  border-radius: 8px;
  font-size: 14px;
  cursor: pointer;
}

</style>