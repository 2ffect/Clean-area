<template>
  <div class="main-container">
    <div class="content-wrapper">
      <!-- 좌측: 채팅창 영역 -->
      <div class="chat-area">
        <h2>
          <span class="highlight">청년정책</span>, 챗봇으로 쉽게 찾아보세요!
        </h2>
        <p class="subtitle">
          청년 우대 금융 상품, 청년 취업 정책, 청년 해외 정책 등 키워드로 찾아보아요.
        </p>
        <div class="chatbot-content">
          <div class="chatbot-chatbox">
            <Chatbot />

            <!-- 로그인 안 한 경우 -->
            <div v-if="!accountStore.isLogin" class="chatbot-overlay">
              <p class="overlay-text">로그인을 하고 챗봇을 이용해보세요!</p>
            </div>

            <!-- 로그인했지만 프로필 정보 없는 경우 -->
            <div v-else-if="isMissingProfile" class="chatbot-overlay">
              <p class="overlay-text">
                <RouterLink :to="{ name: 'chatbot_profile' }">
                  <button class="login-button"> 개인정보 입력하고 챗봇 이용하러 가기 🔒 </button>
                </RouterLink>
              </p>
            </div>
          </div>
        </div>
      </div>
      <!-- 우측: 로그인 박스 및 기타 메뉴 -->
      <div class="right-area">
        <div class="login-box box">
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
              <RouterLink :to="{ name: 'login' }" class="login-button-wrapper">
                <button class="login-button">로그인</button>
              </RouterLink>
              <div class="login-links">
                <RouterLink :to="{ name: 'signup' }" class="signup-link">회원가입</RouterLink>
              </div>
            </div>
          </div>
        </div>

        <div class="policy-box box">
          <div class="box-header">
            <h3 class="box-title">📌 정책 모아보기</h3>
            <RouterLink :to="{ name: 'policy' }">
              <button class="preview-button">정책 바로가기</button>
            </RouterLink>
          </div>
          <ul class="preview-list">
            <!-- 정책 리스트 5개 렌더링 예정 -->
          </ul>
        </div>

        <div class="article-box box">
          <div class="box-header">
            <h3 class="box-title">📰 게시글 모아보기</h3>
            <RouterLink :to="{ name: 'community' }">
              <button class="preview-button">게시판 바로가기</button>
            </RouterLink>
          </div>
          <ul class="preview-list">
            <!-- 게시글 리스트 5개 렌더링 예정 -->
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted , watchEffect } from 'vue'
import { RouterLink } from 'vue-router'
import { useAccountStore } from '@/stores/accounts.js'
import { useChatbotStore } from '@/stores/chatbot.js'
import Chatbot from '@/views/Chatbot/Chatbot.vue'

const accountStore = useAccountStore()
const chatbotStore = useChatbotStore()
const isMissingProfile = ref(false)    

watch(
  () => accountStore.mustLoginRedirect,
  (val) => {
    if (val) {
      alert('로그인해야 이용 가능합니다.')
      accountStore.setMustLoginRedirect(false)
    }
  },
  { immediate: true }
)

watchEffect(async () => {
  if (accountStore.isLogin) {
    const valid = await chatbotStore.checkProfileInfo()
    isMissingProfile.value = !valid
  } else {
    isMissingProfile.value = false
  }
})

</script>

<style scoped>
.main-container {
  max-width: 1280px;
  margin: 0 auto;
  padding: 32px;
  background-color: #f9f9f9;
  font-family: 'Pretendard', sans-serif;
  max-height: 1280px;
  overflow: hidden;
  box-sizing: border-box;
}
.content-wrapper {
  display: flex;
  gap: 24px;
  height: 600px;
  min-height: 480px;
}

.chat-area {
  flex: 3;
  background-color: white;
  border-radius: 12px;
  padding: 20px;
  display: flex;
  flex-direction: column;
  min-width: 0;
  min-height: 0;
}

.chatbot-content {
  background: #e6f0ff;
  border-radius: 12px;
  padding: 18px;
  flex: 1 1 0;
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.chatbot-chatbox {
  position: relative;
  flex: 1 1 0;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);
  padding: 10px;
  overflow-y: auto;
  min-height: 0;
  max-height: 100%;
  overscroll-behavior: contain;
  display: flex;
  flex-direction: column;
}

.chatbot-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(200, 200, 200, 0.7);
  border-radius: 12px;
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 10;
  text-align: center;
  pointer-events: auto;
  animation: fadeIn 0.4s ease-in-out;
}

.overlay-text {
  font-size: 16px;
  color: #333;
  font-weight: bold;
  padding: 16px;
  background-color: rgba(255, 255, 255, 0.8);
  border-radius: 8px;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.1);
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.right-area {
  flex: 2;
  display: flex;
  flex-direction: column;
  gap: 18px;
  min-width: 0;
  min-height: 0;
}

.box {
  background-color: white;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);
  padding: 18px;
  flex: 1 1 0;
  min-height: 0;
  overflow-y: auto;
  overscroll-behavior: contain;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
}

.box-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.box-title {
  font-size: 16px;
  font-weight: bold;
  margin: 0;
}

.preview-list {
  list-style: none;
  padding-left: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 14px;
  color: #444;
}

.preview-button {
  background-color: #0064ff;
  color: white;
  border: none;
  padding: 8px 14px;
  border-radius: 8px;
  font-size: 14px;
  cursor: pointer;
  text-align: center;
  min-width: 110px;
  flex-shrink: 0;
}

.login-button-wrapper {
  display: flex;
  justify-content: center;
  text-decoration: none;
}

.login-button {
  background-color: #0064ff;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 8px;
  font-size: 14px;
  cursor: pointer;
}

.login-text {
  font-size: 14px;
  margin: 12px 0;
  color: #333;
  text-align: center;
}

.login-links {
  margin-top: 8px;
  text-align: center;
}

.signup-link {
  font-size: 12px;
  color: #888;
  text-decoration: none;
}

.highlight {
  color: #0064ff;
}

.subtitle {
  font-size: 14px;
  color: #666;
  margin-bottom: 16px;
}

.links {
  display: flex;
  justify-content: center;
  color: #888;
  gap: 12px;
  font-size: 12px;
}
</style>
