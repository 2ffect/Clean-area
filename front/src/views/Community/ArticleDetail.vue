<template>
<div class="main">
  <h1>게시글 디테일 페이지</h1>
  <div>
    <RouterLink :to="{ name: 'community'}">
      <button>목록 보기</button>
    </RouterLink>
    <p>제목: {{ communityStore.article.title }}</p>
    <p>작성자: {{ communityStore.article.nickname }}</p>
    <p>작성시간: {{ communityStore.article.created_at }}</p>
    <p>내용: {{ communityStore.article.content }}</p>
      <div v-if="isArticleAuthor">
        <RouterLink  :to="{ name: 'article_update', params: { article_id: communityStore.article.id }}">
          <button>수정</button>
        </RouterLink>
        <button @click.prevent="onDeleteArticle">삭제</button>
      </div>
  </div>
  <!-- 스크랩 버튼 -->
  <div >
    <!-- 스크랩 이미 되어있으면 스크랩 취소 -> delete -->
    <button v-if="communityStore.isScrapped" @click.prevent="onUnscrapArticle">스크랩취소</button>
     <!-- 스크랩 안되어있으면 스크랩 버튼 -> post -->
    <button v-else @click.prevent="onScrapArticle">스크랩하기</button>

  </div>
  <!-- 댓글 리스트 -->
  <div class="comments">
    <div v-for="comment in communityStore.comments" :key="comment.id">
      <span>{{ comment.nickname }}</span> : <span>{{ comment.content }}</span> <span>{{ comment.created_at }}</span>
      <span v-if="isCommentAuthor(comment)">
        <button @click.prevent="onDeleteComment(comment.id)">삭제</button>
      </span>
    </div>

    <!-- 댓글 작성 폼 -->
    <form @submit.prevent="onCreateComment">
      <label for="commentContent">댓글 : </label>
      <textarea id="commentContent" v-model="commentContent"></textarea>
      <button type="submit">작성</button>
    </form>
  </div>
</div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useAccountStore } from '@/stores/accounts'
import { useCommunityStore } from '@/stores/community.js'

const route = useRoute()
const communityStore = useCommunityStore()
const accountStore = useAccountStore()
const commentContent = ref('')

// 게시글 작성자 여부
const isArticleAuthor = computed(() => {
  return (
    accountStore.userInfo &&
    communityStore.article &&
    accountStore.userInfo.id === communityStore.article.user_id
  )
})

// 게시글 삭제
const onDeleteArticle = function(){
  communityStore.deleteArticles(route.params.article_id)
}

// 댓글 작성자 여부
const isCommentAuthor = (comment) => {
  return accountStore.userInfo && comment.nickname === accountStore.userInfo.nickname
}

// 댓글 작성 후 리스트 갱신
const onCreateComment = async () => {
  const commentInfo = { content: commentContent.value }
  await communityStore.createComment(commentInfo, route.params.article_id)
  commentContent.value = ''
  await communityStore.getComments(route.params.article_id)
}

// 댓글 삭제 후 리스트 갱신
const onDeleteComment = async (comment_id) => {
  const article_id = route.params.article_id
  await communityStore.deleteComment(article_id, comment_id)
  await communityStore.getComments(article_id)
}

// 게시글 스크랩
const onScrapArticle = function(){
 
  communityStore.scrapArticle(route.params.article_id)
}

// 게시글 스크랩 취소
const onUnscrapArticle = function(){
  communityStore.unscrapArticle(route.params.article_id)
}

// 페이지 진입 시 게시글 + 댓글 불러오기
onMounted(() => {
  communityStore.getArticle(route.params.article_id)
  communityStore.getComments(route.params.article_id)
  communityStore.checkIfScrapped(route.params.article_id)
})
</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
}
</style>
