import SignUpView from '@/views/SignUpView.vue'
import { createRouter, createWebHistory } from 'vue-router'


const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/signup',
      name: 'singup',
      component: SignUpView
    },
  ],
})

export default router
