<template>
  <div>
    <h1>게시글 작성하기</h1>
    <form @submit.prevent="onCreateArticle">
      <label for="title">제목</label>
      <input type="text" id="title" placeholder="제목을 입력하세요" v-model="title">
      <br>
      <br>
      <label for="content">내용</label>
      <textarea id="content" placeholder="내용을 입력하세요" v-model="content"></textarea>
      <br>
      <button type="submit">게시하기</button>
    </form>
    <RouterLink :to="{name:'community'}">
      <button>작성 취소</button>
    </RouterLink>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useCommunityStore } from '@/stores/community.js'

const title = ref(null)
const content = ref(null)
const communityStore = useCommunityStore()

const onCreateArticle = function(){
  const articleInfo = {
    title : title.value,
    content : content.value,
  }
  communityStore.createArticle(articleInfo)
}

</script>

<style scoped>

</style>