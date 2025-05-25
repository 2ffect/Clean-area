<template>
  <div class="content">
    <h1>예금 상품</h1>

    <!-- 은행 선택 -->
    <div class="control-bar">
      <select v-model="selectedBank" @change="getDepositProducts">
        <option value="">전체 은행</option>
        <option v-for="bank in banks" :key="bank" :value="bank">{{ bank }}</option>
      </select>
    </div>

    <!-- 안내 문구 -->
    <p class="info-text">모든 금리는 우대 금리를 모두 반영한 최고 금리로 표시됩니다.</p>
    <p class="info-text">아래 정보는 {{ formattedTime }} 기준 금융감독원으로부터 제공받은 정보입니다.</p>

    <!-- 예금 테이블 -->
    <table class="product-table">
      <thead>
        <tr>
          <th>은행명</th>
          <th>상품명</th>
          <th>6개월</th>
          <th>12개월</th>
          <th>24개월</th>
          <th>36개월</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="product in products" :key="product.fin_prdt_cd">
          <td>{{ product.kor_co_nm }}</td>
          <td>{{ product.fin_prdt_nm }}</td>
          <td :class="{ highlight: maxTerm(product.options) === 6 }">
            {{ getRate(product.options, 6) }}
          </td>
          <td :class="{ highlight: maxTerm(product.options) === 12 }">
            {{ getRate(product.options, 12) }}
          </td>
          <td :class="{ highlight: maxTerm(product.options) === 24 }">
            {{ getRate(product.options, 24) }}
          </td>
          <td :class="{ highlight: maxTerm(product.options) === 36 }">
            {{ getRate(product.options, 36) }}
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { fetchBanks, fetchDepositProducts } from '@/stores/finances.js'

// 은행 이름 리스트 
const banks = ref([])
// 상품 리스트 
const products = ref([])
// 은행 상품 필터
const selectedBank = ref('')

// 호출 시간 기록
const fetchedTime = ref(null)
const formattedTime = ref('')

const router = useRouter()

// 상품 가져오기 + api 호출시간 명시
const getDepositProducts = () => {
  fetchDepositProducts(selectedBank.value)
    .then(res => {
      products.value = res.data
      fetchedTime.value = new Date()
      formattedTime.value = formatDate(fetchedTime.value)
    })
}

// 이자율 가져오기 
const getRate = (options, term) => {
  const opt = options.find(o => o.save_trm === term)
  return opt ? `${opt.intr_rate2}%` : '-'
}

// 최대 이자율 찾기
const maxTerm = (options) => {
  const terms = [6, 12, 24, 36]
  let maxRate = -1
  let maxTerm = null
  for (const term of terms) {
    const opt = options.find(o => o.save_trm === term)
    if (opt && opt.intr_rate2 > maxRate) {
      maxRate = opt.intr_rate2
      maxTerm = term
    }
  }
  return maxTerm
}

// 제공 시간 포맷 함수
const formatDate = (date) => {
  const yyyy = date.getFullYear()
  const mm = String(date.getMonth() + 1).padStart(2, '0')
  const dd = String(date.getDate()).padStart(2, '0')
  const hh = String(date.getHours()).padStart(2, '0')
  const min = String(date.getMinutes()).padStart(2, '0')
  return `${yyyy}/${mm}/${dd} - ${hh}:${min}`
}

onMounted(() => {
  fetchBanks().then(res => banks.value = res.data.banks)
  getDepositProducts()
})

</script>

<style scoped>
.content {
  max-width: 900px;
  margin: 2rem auto;
  font-family: 'Noto Sans KR', sans-serif;
}

.control-bar {
  display: flex;
  justify-content: flex-start;
  align-items: center;
  margin-bottom: 1rem;
}

select {
  padding: 0.5rem;
  font-size: 1rem;
}

.info-text {
  text-align: right;
  font-size: 0.85rem;
  color: #888;
  margin-bottom: 0.5rem;
}

.product-table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 1rem;
}

.product-table th,
.product-table td {
  border: 1px solid #ccc;
  padding: 12px;
  text-align: center;
}

.product-table th {
  background-color: #f5f5f5;
}

.highlight {
  background-color: #fdd;
  font-weight: bold;
}
</style>
