import axios from 'axios'
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { defineStore } from 'pinia'
import { useAccountStore } from './accounts'


export const usePolicyStore = defineStore('policy', () => {
  const accountStore = useAccountStore()
  const policies = ref([])
  const policy = ref([])
  const token = computed(()=> accountStore.token)
  console.log(token.value)
  const POLICY_API_URL = 'http://127.0.0.1:8000/policy'
  const getAllPolicies = function(){
    axios({
        method: 'post',
        url: `${POLICY_API_URL}/save/`,
    })
    .then(res => {
        console.log(res)
        console.log('정책 저장 완료')
    })

  }
  const getPolicies = function(keyword){
    axios({
        method: 'get',
        url: `${POLICY_API_URL}/${keyword}/`,
    })
    .then(res => {
        console.log(res)
        console.log('정책 불러오기 완료')
        policies.value = res.data
    })
    .catch(err => console.log(err))
  }

  const getPolicy = function(policy_id){
    axios({
      method: 'get',
      url: `${POLICY_API_URL}/policy_detail/${policy_id}/`,
    })
    .then(res => {
      console.log(res)
      console.log('정첵 디테일 가져오기 성공')
      policy.value = res.data
    })
    .catch( err=> console.log(err.data))
  }

  return { 
    policies, policy,
    getAllPolicies,
    getPolicies, getPolicy,
  }
}, { persist: true })
