<template>
  <div class="main-container">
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
          <br>
        </div>

        <div class="right-panel">
          <img src="#" alt="챗봇 캐릭터" class="bot-image" />
        </div>
      </div>
    </div>

    <div class="login-box">
      <div class="login-profile">
        <div v-if="accountStore.isLogin">
            <span class="links">
                <RouterLink :to="{name :'user_info'}">마이페이지</RouterLink> |
                <RouterLink :to="{name :'policy_scrap'}">스크랩 한 정책</RouterLink> |
                <RouterLink :to="{name :'article_scrap'}">스크랩 한 게시글</RouterLink> 
            </span> 
        </div>
        <div v-else>
            <p class="login-text">로그인 하시고 맞춤 정책정보 확인해보세요.</p>
            <RouterLink :to="{name :'login'}"><button class="login-button">로그인</button></RouterLink>
            <div class="login-links"><RouterLink :to="{name :'signup'}">회원가입</RouterLink></div>
        </div>
      </div>
    </div>
  </div>

</template>



<script setup>
  import { RouterView, RouterLink } from 'vue-router'
  import { useAccountStore } from '@/stores/accounts.js'
  const accountStore = useAccountStore()

  const logout = function(){
    accountStore.logOut()
  }

  const userinfo = function(){
    accountStore.getUserInfo()
  }

</script>

<style scoped>
.main-container {
  display: flex;
  justify-content: space-between;
  padding: 40px;
  background-color: #f9f9f9;
  font-family: 'Pretendard', sans-serif;
  max-width: 1280px;
  margin: 0 auto;
}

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
  box-shadow: 0 2px 6px rgba(0,0,0,0.1);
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

.login-box {
  flex: 1;
  background: white;
  margin-left: 24px;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0,0,0,0.1);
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
</style>