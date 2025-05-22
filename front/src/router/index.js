import SignUpView from '@/views/SignUpView.vue'
import LogInView from '@/views/LogInView.vue'
import { createRouter, createWebHistory } from 'vue-router'

import Home from '@/components/Home.vue'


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
    }
  ],
})

export default router
