<template>
<div calss="main">
  <h1>청년 정책</h1>
    <nav class="navbar">
      <div class="nav">
        <RouterLink :to="{name: 'finance_policy'}">청년 우대 금융 상품</RouterLink> | 
        <RouterLink :to="{name: 'job_policy'}">청년 취업 정책</RouterLink> | 
        <RouterLink :to="{name: 'global_policy'}">청년 해외 정책</RouterLink> | 
      </div>
    </nav>
    <RouterView />
</div>
</template>

<script setup>
  import { onMounted } from 'vue'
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