<template>
  <div class="main"> 
    <h2>회원가입</h2>
    <div class="signup-container">
      <h3>회원정보입력</h3>
      <p></p>
      <form @submit.prevent="signup">
        <label for="email">이메일 : </label>
        <input type="email" id="email" placeholder="이메일" v-model="email" />
        <br>
        <label for="username">이름 : </label>
        <input type="text" id="username" placeholder="이름" v-model="username">
        <br>
        <label for="nickname">닉네임 : </label>
        <input type="text" id="nickname" placeholder="닉네임" v-model="nickname">
        <br>
        <label for="password1">비밀번호 : </label>
        <input type="password" id="password1" placeholder="비밀번호" v-model="password1">
        <br>
        <label for="password2">비밀번호 확인 : </label>
        <input type="password" id="password2" placeholder="비밀번호 확인"  v-model="password2">
        <br>
        <label for="phonenum">전화번호 : </label>
        <input type="text" placeholder="전화번호" v-model="phonenum"/>
        <br>
        <label for="birthdate"></label>
        <input type="date" id="birthdate" v-model="birthdate" />
        <br>
        <select v-model="gender">
          <option disabled value="">성별 선택</option>
          <option value="M">남자</option>
          <option value="F">여자</option>
        </select>
        <button type="submit">회원가입</button>
      </form>
    </div>
  </div>
</template>

<script setup>
  import { ref } from 'vue'
  import { useAccountStore } from '@/stores/accounts.js'
  const email = ref(null)
  const username = ref(null)
  const nickname = ref(null)
  const password1 = ref(null)
  const password2 = ref(null)
  const phonenum = ref(null)
  const birthdate = ref(null)
  const gender = ref(null)
  const store = useAccountStore()

  const signup = function () {
    const userInfo = {
      email : email.value,
      username : username.value,
      nickname : nickname.value,
      password1 : password1.value,
      password2 : password2.value,
      phonenum : phonenum.value,
      birthdate : birthdate.value,
      gender : gender.value,
    }
    store.createUser(userInfo)
  }

</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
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
