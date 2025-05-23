<template>
  <header>
    <nav class="navbar">
      <div class="nav-left">
        <RouterLink :to="{name: 'home'}" class="logo">오팀장나라</RouterLink>
        <RouterLink :to="{name: 'policy'}">청년정책</RouterLink> | 
        <RouterLink :to="{name: 'map'}">청년센터찾기</RouterLink> | 
        <RouterLink :to="{name: 'community'}">커뮤니티</RouterLink> | 
      </div>
      
      <div class="nav-right">
        <span >
          <span v-if="accountStore.isLogin">
            <!-- 마이페이지 추가해야됨 -->
            <button  @click.prevent="userinfo">마이페이지</button> |
            <button  @click.prevent="logout">로그아웃</button>
          </span>
          <span v-else>
            <RouterLink :to="{ name:'signup' }">회원가입</RouterLink> | 
            <RouterLink :to="{name: 'login'}">
              <button>로그인</button>
            </RouterLink> 

          </span>
        </span>

      </div>
    </nav>
  </header>

  <RouterView />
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
.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 24px 24px;
  border-bottom: 1px solid #ddd;
  background-color: #fff;
  font-family: 'Noto Sans KR', sans-serif;
  max-width: 1280px;
  margin: 0 auto;
}

.nav-left,
.nav-right {
  display: flex;
  gap: 24px;
  align-items: center;
}

.navbar a {
  text-decoration: none;
  color: #333;
  font-weight: 500;
}

.navbar a:hover,
.navbar button:hover {
  color: #007bff;
}

.navbar button {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1rem;
  color: #333;
}

.login-icon {
  margin-right: 4px;
}

.logo {
  font-size: 20px;
  font-weight: bold;
  color: white;
  text-decoration: none;
}
</style>
