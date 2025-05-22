<template>
  <header>
    <nav>
      <RouterLink :to="{ name:'signup' }">회원가입</RouterLink> |  
      <RouterLink :to="{name: 'login'}">로그인</RouterLink> |  
      <button @click.prevent="logout">로그아웃</button>
    </nav>
  </header>
  <RouterView />
</template>

<script setup>
  import { RouterView, RouterLink } from 'vue-router'
  import {useAccountStore} from '@/stores/accounts.js'
  const accountStore = useAccountStore()
  const logout = function(){
    accountStore.logOut()
  }
</script>

<style scoped>
</style>
