<template>
<div class="main">
    <h1>게시글 디테일 페이지</h1>

</div>
</template>

<script setup>
// onmounted? 시리얼라이저로 받아와서 get / put
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'
import { useCommunityStore } from '@/stores/community.js'
const route = useRoute()
const communityStore = useCommunityStore()



</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
}
</style>