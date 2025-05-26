<template>
  <div class="main">
    <div class="article-card">
      <div class="article-header">
        <h2 class="article-title">{{ communityStore.article.title }}</h2>
        <div class="article-meta">
          <span>작성자: {{ communityStore.article.nickname }}</span>
          <span>작성일: {{ communityStore.article.created_at }}</span>
        </div>
      </div>

      <div class="article-content">
        <p>{{ communityStore.article.content }}</p>
      </div>

      <div class="article-actions">
        <RouterLink :to="{ name: 'community' }">
          <button class="btn">목록 보기</button>
        </RouterLink>

        <div v-if="isArticleAuthor" class="author-controls">
          <RouterLink :to="{ name: 'article_update', params: { article_id: communityStore.article.id }}">
            <button class="btn">수정</button>
          </RouterLink>
          <button class="btn delete" @click.prevent="onDeleteArticle">삭제</button>
        </div>

        <div class="scrap-btn">
          <button class="btn" v-if="communityStore.isScrapped" @click.prevent="onUnscrapArticle">스크랩 취소</button>
          <button class="btn" v-else @click.prevent="onScrapArticle">스크랩 하기</button>
        </div>
      </div>
    </div>

    <!-- 댓글 -->
    <div class="comment-section">
      <h3>댓글</h3>
      <div v-for="comment in communityStore.comments" :key="comment.id" class="comment-card">
        <p>
          <strong>{{ comment.nickname }}</strong> : {{ comment.content }}
          <span class="comment-date">{{ comment.created_at }}</span>
          <span v-if="isCommentAuthor(comment)">
            <button class="comment-delete" @click.prevent="onDeleteComment(comment.id)">삭제</button>
          </span>
        </p>
      </div>

      <!-- 댓글 작성 -->
      <form class="comment-form" @submit.prevent="onCreateComment">
        <textarea v-model="commentContent" placeholder="댓글을 입력하세요"></textarea>
        <button type="submit" class="btn">댓글 작성</button>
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
  max-width: 960px;
  margin: 0 auto;
  padding: 32px;
  font-family: 'Pretendard', 'Noto Sans KR', sans-serif;
}

.article-card {
  background-color: #f9f9f9;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.1);
  padding: 24px;
  margin-bottom: 32px;
}

.article-header {
  margin-bottom: 16px;
}

.article-title {
  font-size: 22px;
  color: #333;
  margin-bottom: 8px;
}

.article-meta {
  font-size: 14px;
  color: #777;
  display: flex;
  gap: 20px;
}

.article-content {
  font-size: 16px;
  line-height: 1.6;
  color: #444;
  margin-bottom: 20px;
}

.article-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
}

.author-controls {
  display: flex;
  gap: 10px;
}

.scrap-btn {
  margin-top: 10px;
}

.btn {
  all: unset;
  background-color: #0064ff;
  color: white;
  font-size: 14px;
  font-weight: 600;
  padding: 8px 14px;
  border-radius: 8px;
  cursor: pointer;
  text-align: center;
  margin-right: 10px;
}

.btn:hover {
  background-color: #0053d6;
}

.btn.delete {
  background-color: #e74c3c;
}

.btn.delete:hover {
  background-color: #c0392b;
}

/* 댓글 스타일 */
.comment-section {
  background-color: #f2f5fa;
  border-radius: 12px;
  padding: 24px;
}

.comment-card {
  padding: 10px 0;
  border-bottom: 1px solid #ddd;
}

.comment-date {
  font-size: 12px;
  color: #999;
  margin-left: 10px;
}

.comment-delete {
  all: unset;
  margin-left: 10px;
  color: #e74c3c;
  cursor: pointer;
  font-size: 13px;
}

.comment-form {
  margin-top: 20px;
  display: flex;
  flex-direction: column;
}

.comment-form textarea {
  width: 100%;
  min-height: 80px;
  resize: vertical;
  padding: 10px;
  border-radius: 8px;
  border: 1px solid #ccc;
  font-size: 14px;
  margin-bottom: 10px;
}

</style>
