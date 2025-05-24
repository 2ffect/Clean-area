<template>
<div class="main">
  <h1>커뮤니티</h1>
  <div>
    <ArticleListItem />
  </div>
    <div v-if="accountStore.isLogin">
      <RouterLink :to="{name: 'article_create'}"><button>게시글 작성</button></RouterLink>
    </div>
</div>

</template>

<script setup>
  import { onMounted } from 'vue'
  import { RouterView, RouterLink } from 'vue-router'
  import { useAccountStore } from '@/stores/accounts';
  import ArticleListItem from '@/views/Community/ArticleListItem.vue'
  const accountStore = useAccountStore()

  // token이 있을 경우 유저 정보 다시 불러오기
  onMounted(() => {
    if (accountStore.token.value && !accountStore.userInfo) {
      accountStore.getUserInfo()
    }
  })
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