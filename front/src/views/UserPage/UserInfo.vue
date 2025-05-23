<template>
<div class="main">
  <h1>개인 정보 수정</h1>
    <div class="signup-container">
    <h3>회원정보입력</h3>
    <p></p>
    <form @submit.prevent="updateinfo">
      <label for="email">이메일 : </label>
      <input type="email" id="email" :value="user.email" disabled />
      <br>
      <label for="username">이름 : </label>
      <input type="text" id="username" :value="user.username" disabled />
      <br>
      <label for="nickname">닉네임 : </label>
      <input type="text" id="nickname" v-model="nickname"/>
      <br>
      <label for="phonenum">전화번호 : </label>
      <input type="text" id="phonenum" v-model="phonenum" />
      <br>
      <label for="birthdate">생년월일 : </label>
      <input type="date" id="birthdate" :value="user.birthdate" disabled/>
      <br>
      <select :value="user.gender" disabled>
        <option disabled value="">성별 선택</option>
        <option value="M">남자</option>
        <option value="F">여자</option>
      </select>
      <button type="submit">정보 수정 하기</button>
    </form>
    <br>
    <label for="password1">비밀번호 변경하러 가기 </label>
    <button @click.prevent="goUpdatePw">비밀번호 변경</button>
  </div>
</div>
</template>

<script setup>
  import { ref, computed, onMounted } from 'vue'
  import { useAccountStore } from '@/stores/accounts'
  const accountStore = useAccountStore()
  const user = computed(() => accountStore.userInfo)
  const password = ref('')
  const nickname = ref('')
  const phonenum = ref('')

  const updateinfo = function () {
    const userInfo = {
      nickname : nickname.value,
      password : password.value,
      phonenum : phonenum.value
    }
    accountStore.updateInfo(userInfo)
  }

  const goUpdatePw = function () {
    accountStore.goUpdatePwPage()
  }

  onMounted(() => {
    nickname.value = user.value.nickname
    phonenum.value = user.value.phonenum
    password.value = user.value.password
  })
</script>

<style scoped>
.main {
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