<template>
  <div class="main">
    <h1>정책 스크랩 뷰</h1>
    <div class="card-container">
      <RouterLink :to="{name:'policy_detail', params:{'policy_keyword': policy.plcyKywdNm, 'policy_id': policy.id}}"  class="policy-card" v-for="(policy,index) in policies" :key="index" :policy="policy">
        <p>{{ policy.plcyNm }}</p>
        <p>{{ policy.plcyExplnCn }}</p>
        <p>{{ policy.aplyYmD }}</p>
        
      </RouterLink>

    </div>
    
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useAccountStore } from '@/stores/accounts'

const accountStore = useAccountStore()
const policies = computed(() => accountStore.scrappedPolicy)

onMounted(()=>{
  accountStore.getScrappedPolicy()
})
</script>

<style scoped>
.main {
  max-width: 1280px;
  margin: 0 auto;
}

.card-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px;
  padding: 20px;
}

.policy-card {
  text-decoration: none; 
  color: inherit;    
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

</style>