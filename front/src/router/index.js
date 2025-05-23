import SignUpView from '@/views/SignUpView.vue'
import LogInView from '@/views/LogInView.vue'
import { createRouter, createWebHistory } from 'vue-router'

import Home from '@/components/Home.vue'
import Policy from '@/components/Policy.vue'
import Map from '@/components/Map.vue'
import Community from '@/components/Community.vue'
import User from '@/components/User.vue'
import UserInfo from '@/views/UserPage/UserInfo.vue'
import PolicyScrap from '@/views/UserPage/PolicyScrap.vue'
import ArticleScrap from '@/views/UserPage/ArticleScrap.vue'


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
      component: Community
    },
    {
      path: '/user',
      name: 'user',
      component: User,
      children: [
        {
          path: '/userinfo',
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
        }
      ]
    },
  ],
})

export default router
