<template>
  <div class="container">
    <h1>게시글 스크랩 뷰</h1>
    <RouterLink
      v-for="(article, index) in articles"
      :key="article.id"
      :to="{ name: 'article_detail', params: { article_id: article.id } }"
      class="card"
    >
      <h2 class="title">제목 : {{ article.title }}</h2>
      <p class="date">작성일 : {{ formatDate(article.created_at) }}</p>
    </RouterLink>
  </div>
</template>


<script setup>
import { computed, onMounted } from 'vue'
import { useAccountStore } from '@/stores/accounts'
import { RouterLink } from 'vue-router'

const accountStore = useAccountStore()
const articles = computed(() => accountStore.scrappedArticle)

// 날짜 YYYY-MM-DD 형식으로 변환
const formatDate = (dateStr) => {
  return dateStr ? dateStr.slice(0, 10) : ''
}

onMounted(()=>{
  accountStore.getScrappedArticle()
})

</script>

<style scoped>
.container {
  max-width: 800px;
  margin: 0 auto;
  padding: 16px;
  font-family: 'Noto Sans KR', sans-serif;
  max-width: 1280px;
  margin: 0 auto;
}

.card {
  display: block;
  text-decoration: none;
  color: inherit;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 12px;
  background-color: #fafafa;
  box-shadow: 0 2px 4px rgba(0,0,0,0.05);
  transition: transform 0.2s ease;
}


.card:hover {
  transform: translateY(-2px);
}

.title {
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 8px;
}

.date {
  font-size: 14px;
  color: #666;
}

</style>