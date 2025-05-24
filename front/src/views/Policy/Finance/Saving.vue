<template>
  <div class="link-container">
    <RouterLink
      :to="{ name: 'deposit' }"
      class="link-button"
      :class="{ active: route.name === 'deposit' }"
    >예금 상품</RouterLink>

    <RouterLink
      :to="{ name: 'saving' }"
      class="link-button"
      :class="{ active: route.name === 'saving' }"
    >적금 상품</RouterLink>

    <RouterLink
      :to="{ name: 'info' }"
      class="link-button"
      :class="{ active: route.name === 'info' }"
    >주식 정보</RouterLink>
  </div>
</template>

<script setup>
import { RouterLink, useRoute } from 'vue-router'
const route = useRoute()
</script>

<style scoped>
.link-container {
  display: flex;
  justify-content: center;
  gap: 24px;
  margin-top: 40px;
}

.link-button {
  background-color: #e0e0e0;
  color: #333;
  padding: 12px 24px;
  border-radius: 8px;
  text-decoration: none;
  font-size: 18px;
  font-weight: bold;
  transition: all 0.3s ease;
}

.link-button:hover {
  background-color: #d0d0d0;
}

.link-button.active {
  background-color: #0064ff;
  color: white;
}
</style>
