import axios from 'axios'
import { ref } from 'vue'
import { defineStore } from 'pinia'

export const useCommunityStore = defineStore('community', () => {
  const articles = ref([])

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
      data: payload
    })
    .then(res => {
      console.log(res)
      
    })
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
    getArticles,
  }
})
