<template>
  <h1>주식 정보</h1>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { fetchBanks, fetchDepositProducts } from '@/stores/finances.js'

const route = useRoute()
const banks = ref([])
const products = ref([])
const selectedBank = ref('')

// 데이터 불러오는 함수
const getDepositProducts = () => {
  fetchDepositProducts(selectedBank.value)
    .then(res => products.value = res.data)
}

// 최초 마운트 시
onMounted(() => {
  fetchBanks().then(res => banks.value = res.data.banks)
  getDepositProducts()
})

// 라우트 변경 감지 시 다시 불러오기
watch(() => route.fullPath, () => {
  getDepositProducts()
})
</script>


<style scoped>

</style>
