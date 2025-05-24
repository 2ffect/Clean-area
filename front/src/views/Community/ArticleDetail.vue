<template>
<div class="main">
    <h1>게시글 디테일 페이지</h1>
  <!-- 게시글의 디테일 -->
    <div>
      <RouterLink :to="{ name: 'community'}">
        <button>목록 보기</button>
      </RouterLink>
      <p>제목: {{ communityStore.article.title }}</p>
      <p>작성자: {{ communityStore.article.nickname }}</p>
      <p>작성시간: {{ communityStore.article.created_at }}</p>
      <p>내용: {{ communityStore.article.content }}</p>
      <div v-if="isAuthor">
        <RouterLink  :to="{ name: 'article_update', params: { article_id: communityStore.article.id }}">
          <button>수정</button>
        </RouterLink>
        <button @click.prevent="onDeleteArticle">삭제</button>
      </div>
      
    </div>
    <!-- 댓글 -->
     <div class="comments">
        <div v-for="comment in communityStore.comments"
          :key="comment.id"
        >
          <span>{{ comment.nickname }}</span> : <span>{{ comment.content }}</span> <span>{{ comment.created_at }}</span>
        </div>
     </div>
</div>
</template>

<script setup>
// onmounted? 시리얼라이저로 받아와서 get / put
import { ref, computed, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useAccountStore } from '@/stores/accounts'
import { useCommunityStore } from '@/stores/community.js'
const route = useRoute()
const communityStore = useCommunityStore()
const accountStore = useAccountStore()

const isAuthor = computed(() => {
  return (
    accountStore.userInfo &&
    communityStore.article &&
    accountStore.userInfo.id === communityStore.article.user_id
  )
})

const onDeleteArticle = function(){
  communityStore.deleteArticles(route.params.article_id)
}

onMounted(()=>{
  // router.params.article_id
  communityStore.getComments(route.params.article_id)
  communityStore.getArticle(route.params.article_id)
})

</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
}
</style>