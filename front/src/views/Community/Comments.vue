<template>
    <div>
        <h3>댓글</h3>
        <form @submit.prevent="">
            <input type="text">
            <button type="submit">작성</button>
        </form>
    </div>
</template>

<script setup>
import { onMounted } from 'vue'

onMounted(()=>{
    // axios get 요청으로 article_id가 일치하는 게시글의 작성되어있는 댓글 get
    // axios post 요청으로 댓글 작성 form
})
</script>

<style  scoped>

</style>