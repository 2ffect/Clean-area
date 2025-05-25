<template>
  <div class="main">
    <h1>우대 금융</h1>

    <div class="card-container">
      <div class="policy-card" v-for="policy in policyStore.policies" :key="policy.plcyNo">
        <h3>{{ policy.plcyNm }}</h3>
        <p>{{ policy.plcyExplnCn }}</p>
        <p><strong>신청 기간:</strong> {{ policy.aplyYmD }}</p>
      </div>
    </div>

    <RouterLink :to="{ name: 'deposit' }">
      <p class="link-text">다른 금융 상품이 궁금하다면 ?</p>
    </RouterLink>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { usepolicyStore } from '@/stores/policy'

const policyStore = usepolicyStore()

onMounted(() => {
  policyStore.getPolicies('finance')
})
</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
  padding: 20px;
}

.card-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px;
  padding: 20px 0;
}

.policy-card {
  background-color: #edf5fa;
  border-radius: 12px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
  padding: 16px;
  transition: transform 0.2s ease;
}

.policy-card:hover {
  transform: translateY(-5px);
}

.policy-card h3 {
  margin-top: 0;
  font-size: 1.2rem;
  color: #333;
}

.policy-card p {
  font-size: 0.95rem;
  color: #555;
  margin-bottom: 0.5em;
}

.link-text {
  text-align: center;
  color: #0077cc;
  font-weight: bold;
  margin-top: 30px;
  transition: color 0.3s ease;
  cursor: pointer;
}

.link-text:hover {
  color: #005fa3;
}
</style>
