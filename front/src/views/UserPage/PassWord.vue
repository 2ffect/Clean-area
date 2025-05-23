<template>
<div class="main">
  <h1>비밀번호 변경</h1>
    <div class="signup-container">
    <h3>비밀번호 입력</h3>
    <p></p>
    <form @submit.prevent="updatePW">
      <label for="password1">변경 할 비밀번호: </label>
      <input type="password" id="password1" placeholder="새로운 비밀번호를 입력하세요." v-model="password1">
      <label for="password2">비밀번호 확인: </label>
      <input type="password" id="password2" placeholder="한번 더 입력하세요." v-model="password2">
      <button type="submit">비밀번호 변경</button>
    </form>
  </div>
</div>
</template>

<script setup>
  import { ref } from 'vue'
  import { useAccountStore } from '@/stores/accounts'
  const accountStore = useAccountStore()

  const password1 = ref(null)
  const password2 = ref(null)

  const updatePW = function () {
    const userInfo = {
      new_password1 : password1.value,
      new_password2 : password2.value
    }
    accountStore.updatePassword(userInfo)
  }

</script>

<style scoped>
.main = {
  max-width: 1280px;
  margin: 0 auto;
}

.navbar {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 24px 24px;
  border-bottom: 1px solid #ddd;
  background-color: #fff;
  font-family: 'Noto Sans KR', sans-serif;
}

.nav {
  display: flex;
  gap: 24px;
  align-items: center;
}

.navbar a {
  text-decoration: none;
  color: #333;
  font-weight: 500;
}

.navbar a:hover,
.navbar button:hover {
  color: #007bff;
}

.navbar button {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1rem;
  color: #333;
}

.login-icon {
  margin-right: 4px;
}
.signup-container {
  max-width: 400px;
  margin: 40px auto;
  padding: 20px;
  border: 1px solid #ddd;
  border-radius: 8px;
  background: #f9f9f9;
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