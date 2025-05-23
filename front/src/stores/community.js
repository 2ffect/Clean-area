import axios from 'axios'
import { ref } from 'vue'
import { defineStore } from 'pinia'

export const useCommunityStore = defineStore('community', () => {
  const articles = ref([])

  const COMMUNITY_API_URL = 'http://127.0.0.1:8000/community'
  const getArticles = function () {
    axios({
      method: 'get',
      url: `${COMMUNITY_API_URL}/list/`
    })
    .then(res => articles.value = res.data)
  }

  return { 
    articles, 
    getArticles,
  }
})
