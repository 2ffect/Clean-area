<template>
  <div class="main">
    <h1>우대 금융</h1>
    <RouterLink :to="{name : 'deposit'}" >
      <p>다른 금융 상품이 궁금하다면 ?</p>
    </RouterLink>
  </div>
</template>

<script setup>
  import { RouterView, RouterLink } from 'vue-router'


</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
}
</style>