<template>
  <header>
    <nav>
      <RouterLink :to="{ name:'signup' }">회원가입</RouterLink> |  
      <span >
        <span v-if="accountStore.isLogin">
          <!-- 마이페이지 추가해야됨 -->
          <button  @click.prevent="logout">로그아웃</button>
        </span>
        
        <RouterLink v-else :to="{name: 'login'}">
          <button>로그인</button>
        </RouterLink> 
      </span>
    
        

  
    </nav>
  </header>
  <RouterView />
</template>

<script setup>
  import { RouterView, RouterLink } from 'vue-router'
  import {useAccountStore} from '@/stores/accounts.js'
  const accountStore = useAccountStore()
  console.log(accountStore.token.value)
  const logout = function(){
    accountStore.logOut()
  }
</script>

<style scoped>
</style>
