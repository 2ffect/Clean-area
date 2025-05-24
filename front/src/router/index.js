import SignUpView from '@/views/UserPage/SignUpView.vue'
import LogInView from '@/views/UserPage/LogInView.vue'
import { createRouter, createWebHistory } from 'vue-router'
import { useAccountStore } from '@/stores/accounts'

import Home from '@/components/Home.vue'
import Policy from '@/components/Policy.vue'
import Map from '@/components/Map.vue'
import Community from '@/components/Community.vue'
import User from '@/components/User.vue'
import UserInfo from '@/views/UserPage/UserInfo.vue'
import PolicyScrap from '@/views/UserPage/PolicyScrap.vue'
import ArticleScrap from '@/views/UserPage/ArticleScrap.vue'
import PassWord from '@/views/UserPage/PassWord.vue'
import ArticleDetail from '@/views/Community/ArticleDetail.vue'
import ArticleCreate from '@/views/Community/ArticleCreate.vue'
import ArticleUpdate from '@/views/Community/ArticleUpdate.vue'


const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: Home
    },
    {
      path: '/signup',
      name: 'signup',
      component: SignUpView
    },
    {
      path: '/login',
      name: 'login',
      component: LogInView
    },
    {
      path: '/policy',
      name: 'policy',
      component: Policy
    },
    {
      path: '/map',
      name: 'map',
      component: Map
    },
    {
      path: '/community',
      name: 'community',
      component: Community,
      // children: [
      //   {
      //     path: '/article_create',
      //     name: 'article_create',
      //     component: ArticleDetail
      //   }
      // ]
    },
    {
      path: '/article_create',
      name: 'article_create',
      component: ArticleCreate
    },
    {
      path: '/article_detail/:article_id',
      name: 'article_detail',
      component: ArticleDetail
    },
    {
      path: '/article_update/:article_id',
      name: 'article_update',
      component: ArticleUpdate
    },
    {
      path: '/user',
      component: User,
      children: [
        {
          path: '/user',
          name: 'user_info',
          component: UserInfo
        },
        {
          path: '/policy_scrap',
          name: 'policy_scrap',
          component: PolicyScrap
        },
        {
          path: '/article_scrap',
          name: 'article_scrap',
          component: ArticleScrap
        },
        {
          path: '/user_pw',
          name: 'password_update',
          component: PassWord
        }
      ]
    },
  ],
  
})

// 비로그인 상태로 커뮤니티 접근 시 홈으로 돌려보내기
router.beforeEach((to, from, next) => {
  const store = useAccountStore()
  if (to.name === 'community' && !store.isLogin) {
    store.setMustLoginRedirect(true)
    return next({ name: 'home' })
  }
  next()
})


export default router
