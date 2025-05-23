<template>
  <div>
    <h1>정책 스크랩 뷰</h1>
    <div v-for="policy in policies" :key="policy.plcyNm" :policy="policy">
      <p></p>
    </div>
    <!-- <p>{{ scrappedPolicy.aplyYmD }}</p> -->
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAccountStore } from '@/stores/accounts'

const accountStore = useAccountStore()
const policies = ref(accountStore.scrappedPolicy)

onMounted(()=>{
  accountStore.getScrappedPolicy()
})
</script>

<style scoped>

</style>