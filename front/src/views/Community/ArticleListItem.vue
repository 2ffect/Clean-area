<template>
<div class="main">
  <RouterLink :to="{name:'article_detail', params:{'article_id': article.id}}" v-for="(article,index) in communityStore.articles" :key="article.id" :article="article" >
    <span>
      <p>{{ index + 1 }}번 게시글  |   {{ article.title }}  |  {{ article.nickname }}</p>
    </span>
    
  </RouterLink>

</div>
</template>

<script setup>
import { onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useCommunityStore } from '@/stores/community.js'
const communityStore = useCommunityStore()

onMounted(()=>{
  communityStore.getArticles()
})

</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
}
</style>