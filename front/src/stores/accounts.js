
import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import { useRouter } from 'vue-router'
import axios from 'axios'

export const useAccountStore = defineStore('account', () => {
  const token = ref('')
  const userInfo = ref('')
  const scrappedPolicy = ref('')
  const ACCOUNT_API_URL = 'http://127.0.0.1:8000/accounts'
  const isLogin = computed(() =>{
    return token.value ? true : false
  })
  const router = useRouter()

  const createUser = function (payload) {
    axios ({
      method : 'post',
      url : `${ACCOUNT_API_URL}/signup/`,
      data : payload
    })
      .then (res => {
        console.log(res.data)
        console.log('가입 완료')
      })
      .catch(err => console.log(err))
  }

  const logIn = function (payload) {
    axios ({
      method : 'post',
      url : `${ACCOUNT_API_URL}/login/`,
      data : {
        ...payload
        // username : username,
        // password : password,
      }
    })
      .then (res => {
        console.log('로그인 성공')
        // console.log(res)
        token.value = res.data.key
        router.push({name:'home'})
      })
      .catch(err => console.log(err.data))
  }

  const logOut = function () {
    axios({
      method: 'post',
      url : `${ACCOUNT_API_URL}/logout/`,
      headers: {
        Authorization: `Token ${token.value}`
      }
    })
    .then((res) => {
      console.log('로그아웃 성공')
      token.value = ''
      router.push({name:'home'})
    })
    .catch(err => console.log(err.data))
  }

  // 마이페이지 클릭 시 유저 정보 가져오기
  const getUserInfo = function () {
    axios({
      method: 'get',
      url : `${ACCOUNT_API_URL}/user/`,
      headers: {
        Authorization: `Token ${token.value}`
      }
    })
    .then((res) => {
      console.log('유저정보 가져옴')
      console.log(res)
      userInfo.value = ''
      router.push({name:'user_info'})
    })
    .catch(err => console.log(err))
  }

  // 내가 스크랩 한 정책 클릭 시 스크랩한 정책 가져오기
  const getScrappedPolicy = function(){
    axios({
      method: 'get',
      url : `${ACCOUNT_API_URL}/policy_scrap/`,
      headers: {
        Authorization: `Token ${token.value}`
      }
    })
    .then((res)=>{
      console.log('스크랩 정책 가져옴')
      console.log(res)
      scrappedPolicy.value = res.data
      console.log(scrappedPolicy)
    })
    .catch(err => console.log(err))
  }
  return {
    ACCOUNT_API_URL,
    token, isLogin, userInfo, scrappedPolicy,
    createUser,
    logIn,
    logOut,
    getUserInfo,
    getScrappedPolicy,
  }
}, { persist: true })
