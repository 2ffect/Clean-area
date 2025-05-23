<template>
  <div class="signup-container">
      <form @submit.prevent="onLogIn">
          <label for="email">이메일: </label>
          <input type="email" id="email" placeholder="이메일" v-model="email">
          <br>
          <label for="password">비밀번호: </label>
          <input type="password" id="password" placeholder="비밀번호" v-model="password">
          <br>
          <button type="submit">로그인</button>
      </form>
  </div>
</template>

<script setup>
    import { ref } from 'vue'
    import { useAccountStore } from '@/stores/accounts.js'
    const email = ref(null)
    const password = ref(null)
    const store = useAccountStore()

    const onLogIn = function(){
      const userInfo = {
        email: email.value,
        password: password.value,
      }
      store.logIn(userInfo)
    }
</script>

<style scoped>

.signup-container {
  max-width: 400px;
  margin: 40px auto;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
  background: #f9f9f9;
  max-width: 1280px;
  margin: 0 auto;
}
input, select {
  width: 100%;
  margin: 8px 0;
  padding: 10px;
  box-sizing: border-box;
}
button {
  width: 100%;
  padding: 10px;
  margin-top: 12px;
  background-color: dodgerblue;
  color: white;
  border: none;
  border-radius: 4px;
  font-weight: bold;
  cursor: pointer;
}
</style>