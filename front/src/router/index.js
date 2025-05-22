import SignUpView from '@/views/SignUpView.vue'
import LogInView from '@/views/LogInView.vue'
import { createRouter, createWebHistory } from 'vue-router'

import Home from '@/components/Home.vue'
import Policy from '@/components/Policy.vue'
import Map from '@/components/Map.vue'
import Community from '@/components/Community.vue'
import User from '@/components/User.vue'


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
      component: User
    }
  ],
})

export default router
