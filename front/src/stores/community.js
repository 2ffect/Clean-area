import axios from 'axios'
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { defineStore } from 'pinia'
import { useAccountStore } from './accounts'


export const useCommunityStore = defineStore('community', () => {
  const accountStore = useAccountStore()
  // accountStore의 token이 이미 ref이기 때문에 그냥 가져와서 쓰기만 하면됨
  // 다시 ref나 computed를 쓰면 이중참조..? 근데 됐음.. 뭥미
  // token은 객체로 넘어옴.. token.value를 token에 넣고, token은 반응형이니까
  // token.value.. 로 해야..
  // 모르겟다.. 
  const token = computed(()=> accountStore.token.value)
  const articles = ref([])
  const router = useRouter()

  console.log(token.value)
  const COMMUNITY_API_URL = 'http://127.0.0.1:8000/community'
  // 게시글 전체 조회
  const getArticles = function () {
    axios({
      method: 'get',
      url: `${COMMUNITY_API_URL}/list/`
    })
    .then(res => {
      console.log(res)
      articles.value = res.data}
    )
  }
  // 게시글 create
  const createArticle = function(payload){
    axios({
      method: 'post',
      url: `${COMMUNITY_API_URL}/article_create/`,
      headers: {
        Authorization: `Token ${token.value}`
      },
      data: payload
    })
    .then(res => {
      console.log(res)
      router.push({name:'community'})
    })
    .catch(err => console.log(err.data))
  }
  // 게시글 디테일 조회
  const getArticle = function(){
    axios({
      method: 'get',
      url: `${COMMUNITY_API_URL}/`

    })
  }
  
  return { 
    articles, 
    getArticles, createArticle
  }
})
