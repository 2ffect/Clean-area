<template>
  <header>
    <nav class="navbar">
      <div class="nav-left">
        <RouterLink :to="{name: 'home'}" class="logo">
          <img src="/logo.png" alt="로고" class="logo-img" />
        </RouterLink>
        <RouterLink :to="{name: 'finance_policy'}">청년정책</RouterLink> | 
        <RouterLink :to="{name: 'map'}">청년센터찾기</RouterLink> | 
        <span class="nav-link" @click="goToCommunity">커뮤니티</span> | 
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
  import { watch } from 'vue'
  import { RouterView, RouterLink, useRouter, useRoute } from 'vue-router'
  import { useAccountStore } from '@/stores/accounts.js'
  const accountStore = useAccountStore()
  const router = useRouter()
  const route = useRoute()


  const logout = function(){
    accountStore.logOut()
  }

  const userinfo = function(){
    const shouldRedirect = true
    accountStore.getUserInfo(shouldRedirect)
  }

  const goToCommunity = () => {

    if (!accountStore.isLogin) {
      alert('로그인해야 이용 가능합니다.')
      return
    }
    router.push({ name: 'community' })
  }

</script>

<style scoped>
 .navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 32px;
  border-bottom: 1px solid #e6eaf2;
  background-color: #f9f9f9;
  font-family: 'Pretendard', 'Noto Sans KR', sans-serif;
  max-width: 1280px;
  margin: 0 auto;
  border-radius: 0 0 12px 12px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
  box-sizing: border-box;
}

.nav-left,
.nav-right {
  display: flex;
  gap: 22px;
  align-items: center;
}

.logo {
  display: flex;
  align-items: center;
  /* 배경색 없음 */
  background: none;
  box-shadow: none;
  border-radius: 0;
  padding: 0;
  /* 호버 효과 제거 */
}

.logo:hover,
.logo:active,
.logo:focus {
  background: none;
  color: inherit;
  /* 호버 효과 완전 제거 */
  pointer-events: auto;
}

.logo-img {
  height: 80px;   /* 원하는 만큼 크게 조정 */
  width: auto;
  display: block;
  margin-right: 0;
  /* 둥근 모서리나 그림자 등 추가 스타일 없음 */
}


.navbar a,
.nav-link {
  text-decoration: none;
  color: #333;
  font-weight: 500;
  font-size: 16px;
  transition: color 0.18s;
  padding: 4px 8px;
  border-radius: 6px;
}

.navbar a:hover,
.nav-link:hover {
  color: #0064ff;
  background: #eef4ff;
}

.navbar button {
  border: none;
  border-radius: 8px;
  padding: 7px 18px;
  font-size: 15px;
  font-family: inherit;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.18s;
  margin-left: 2px;
}

.navbar button:hover {
  background-color: #f9f9f9;
}

.navbar .signup-link {
  font-size: 13px;
  color: #888;
  text-decoration: none;
  margin-right: 2px;
  transition: color 0.18s;
}

.navbar .signup-link:hover {
  color: #0064ff;
}

@media (max-width: 900px) {
  .navbar {
    flex-direction: column;
    gap: 12px;
    padding: 16px 8px;
    border-radius: 0 0 8px 8px;
  }
  .nav-left, .nav-right {
    gap: 12px;
  }
  .logo {
    font-size: 17px;
    padding: 4px 10px;
  }
}

</style>
