<template>
  <div class="content">
    <h1>적금 상품</h1>

    <!-- 은행 선택 + 적립 방식 선택 -->
    <div class="control-bar">
      <!-- 은행 선택 -->
      <select v-model="selectedBank" @change="getSavingProducts">
        <option value="">전체 은행</option>
        <option v-for="bank in banks" :key="bank" :value="bank">{{ bank }}</option>
      </select>

      <!-- 적립 방식 토글 -->
      <div class="saving-type-toggle">
        <button
          :class="{ active: selectedType === '정액적립식' }"
          @click="selectedType = '정액적립식'"
        >
          정액적립식
        </button>
        <button
          :class="{ active: selectedType === '자유적립식' }"
          @click="selectedType = '자유적립식'"
        >
          자유적립식
        </button>
      </div>
    </div>

    <!-- 안내 문구 -->
    <p class="info-text">모든 금리는 우대 금리를 모두 반영한 최고 금리로 표시됩니다.</p>
    <p class="info-text">아래 정보는 {{ formattedTime }} 기준 금융감독원으로부터 제공받은 정보입니다.</p>
    
    <!-- 적금 테이블 -->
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
        <tr v-for="product in filteredProducts" :key="product.fin_prdt_cd">
          <td>{{ product.kor_co_nm }}</td>
          <td>{{ product.fin_prdt_nm }}</td>
          <td :class="{ highlight: highestRateTerm(product) === 6 }">{{ rateByTerm(product, 6) }}</td>
          <td :class="{ highlight: highestRateTerm(product) === 12 }">{{ rateByTerm(product, 12) }}</td>
          <td :class="{ highlight: highestRateTerm(product) === 24 }">{{ rateByTerm(product, 24) }}</td>
          <td :class="{ highlight: highestRateTerm(product) === 36 }">{{ rateByTerm(product, 36) }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { fetchBanks, fetchSavingProducts } from '@/stores/finances.js'

const banks = ref([])
const products = ref([])
const router = useRouter()
const selectedBank = ref('')
const selectedType = ref('정액적립식')
// 호출 시간 기록
const fetchedTime = ref(null)
const formattedTime = ref('')

const getSavingProducts = () => {
  fetchSavingProducts(selectedBank.value).then(res => {
    products.value = res.data
      fetchedTime.value = new Date()
      formattedTime.value = formatDate(fetchedTime.value)
  })
}

onMounted(() => {
  fetchBanks().then(res => (banks.value = res.data.banks))
  getSavingProducts()
})

const rateByTerm = (product, term) => {
  const option = product.options.find(opt => opt.save_trm === term && opt.rsrv_type_nm === selectedType.value)
  return option ? `${option.intr_rate2}%` : '-'
}

const highestRateTerm = (product) => {
  const filtered = product.options.filter(opt => opt.rsrv_type_nm === selectedType.value)
  if (!filtered.length) return null
  const maxOption = filtered.reduce((a, b) => (a.intr_rate2 > b.intr_rate2 ? a : b))
  return maxOption.save_trm
}

const filteredProducts = computed(() =>
  products.value.filter(product => product.options.some(opt => opt.rsrv_type_nm === selectedType.value))
)

// 제공받은 시간 포맷 함수
const formatDate = (date) => {
  const yyyy = date.getFullYear()
  const mm = String(date.getMonth() + 1).padStart(2, '0')
  const dd = String(date.getDate()).padStart(2, '0')
  const hh = String(date.getHours()).padStart(2, '0')
  const min = String(date.getMinutes()).padStart(2, '0')
  return `${yyyy}/${mm}/${dd} - ${hh}:${min}`
}

</script>

<style scoped>
.content {
  max-width: 900px;
  margin: 2rem auto;
  font-family: 'Noto Sans KR', sans-serif;
}

.control-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

select {
  padding: 0.5rem;
  font-size: 1rem;
}

.saving-type-toggle {
  display: flex;
  gap: 8px;
}

.saving-type-toggle button {
  padding: 6px 12px;
  border: 1px solid #ccc;
  background: white;
  cursor: pointer;
}

.saving-type-toggle .active {
  background-color: #007bff;
  color: white;
  font-weight: bold;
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
