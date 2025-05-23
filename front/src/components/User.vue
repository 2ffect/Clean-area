<template>
<div calss="main">
  <h1>마이페이지</h1>
    <nav class="navbar">
      <div class="nav">
        <RouterLink :to="{name: 'user_info'}">개인 정보 수정</RouterLink> | 
        <RouterLink :to="{name: 'policy_scrap'}">내가 스크랩 한 정책</RouterLink> | 
        <RouterLink :to="{name: 'article_scrap'}">내가 스크랩 한 게시글</RouterLink> | 
      </div>
    </nav>
</div>
<RouterView />
</template>

<script setup>
  import { RouterView, RouterLink } from 'vue-router'

</script>

<style scoped>

h1 {
  max-width: 1280px;
  margin: 0 auto;
}

.main {
  max-width: 1280px;
  margin: 0 auto;
}

.navbar {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 24px 24px;
  border-bottom: 1px solid #ddd;
  background-color: #fff;
  font-family: 'Noto Sans KR', sans-serif;
  max-width: 1280px;
  margin: 0 auto;
}


.nav {
  display: flex;
  gap: 24px;
  align-items: center;
  max-width: 1280px;
  margin: 0 auto;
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


</style>