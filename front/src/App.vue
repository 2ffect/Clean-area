<template>
  <header>
    <nav>
      <RouterLink :to="{ name:'singup' }">회원가입</RouterLink> |  
    </nav>
  </header>
  <RouterView />
</template>

<script setup>
  import { RouterView, RouterLink } from 'vue-router'
</script>

<style scoped>
</style>
