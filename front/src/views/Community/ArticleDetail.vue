<template>
<div class="main">
    <h1>게시글 디테일 페이지</h1>
  <!-- 게시글의 디테일 -->
    <div>
      <p>제목: {{ communityStore.article.title }}</p>
      <p>작성자: {{ communityStore.article.nickname }}</p>
      <p>작성시간: {{ communityStore.article.created_at }}</p>
      <p>내용: {{ communityStore.article.content }}</p>

      <!-- 마저해야됨!!!!!! -->
      <!-- 현재 사용자 === 게시글 작성자 일치하면 수정버튼 출력!!!!!!!!! -->
      <RouterLink :to="{name:'article_update'}">
        <button>수정</button>
      </RouterLink>
    </div>


      <!-- 게시글에 대한 댓글 출력할 곳 -->
       
  <Comments />
</div>
</template>

<script setup>
// onmounted? 시리얼라이저로 받아와서 get / put
import { ref, computed, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useCommunityStore } from '@/stores/community.js'
import Comments from '@/views/Community/Comments.vue'
const route = useRoute()
const communityStore = useCommunityStore()

onMounted(()=>{
  // router.params.article_id
  communityStore.getArticle(route.params.article_id)
})

</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
}
</style>