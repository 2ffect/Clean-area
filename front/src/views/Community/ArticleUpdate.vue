<template>
    <div>
        <form @submit.prevent="onUpdateArticle">
            <label for="title">제목</label>
            <input type="text" id="title" v-model="title">
            <br>
            <br>
            <label for="content">내용</label>
            <textarea id="content" v-model="content" ></textarea>
            <br>
            <button type="submit">수정</button>
        </form>
        <RouterLink :to="{name:'article_detail', params:{'article_id': route.params.article_id}}">
            <button>수정 취소</button>
        </RouterLink>
    </div>
</template>

<script setup>
// put 요청
import { ref, computed, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useCommunityStore } from '@/stores/community'
const communityStore = useCommunityStore()
const route = useRoute()
const article = computed(()=> communityStore.article)
const title = ref('')
const content = ref('')

const onUpdateArticle = function(){
    const articleInfo = {
        title: title.value,
        content: content.value
    }
    communityStore.updateArticle(articleInfo, route.params.article_id)
}

onMounted(()=>{
    title.value = article.value.title
    content.value = article.value.content
})

</script>

<style  scoped>

</style>