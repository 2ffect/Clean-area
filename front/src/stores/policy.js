import axios from 'axios'
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { defineStore } from 'pinia'
import { useAccountStore } from './accounts'


export const usepolicyStore = defineStore('policy', () => {
  const accountStore = useAccountStore()
  const policies = ref([])

  const token = computed(()=> accountStore.token)
  console.log(token.value)
  const POLICY_API_URL = 'http://127.0.0.1:8000/policy'
  const getAllPolicies = function(){
    axios({
        method: 'post',
        url: `${POLICY_API_URL}/save`,
    })
    .then(res => {
        console.log(res)
        console.log('정책 저장 완료')
    })

  }
  const getPolicies = function(keyword){
    axios({
        method: 'get',
        url: `${POLICY_API_URL}/${keyword}`,
    })
    .then(res => {
        console.log(res)
        console.log('정책 불러오기 완료')
        policies.value = res.data
    })
    .catch(err => console.log(err))
  }

  return { 
    policies,
    getAllPolicies,
    getPolicies,
  }
})
