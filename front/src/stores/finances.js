import axios from 'axios'

const FINANCE_API_URL = 'http://localhost:8000/finances'

// 전체 은행 목록 조회
export function fetchBanks() {
  return axios.get(`${FINANCE_API_URL}/banks/`)
}

// 예금 상품 조회 (은행 필터 적용 가능)
export function fetchDepositProducts(bank = '') {
  const url = bank ? `${FINANCE_API_URL}/deposit-products/?bank=${bank}` : `${FINANCE_API_URL}/deposit-products/`
  return axios.get(url)
}

// 적금 상품 조회 (은행 필터 적용 가능)
export function fetchSavingProducts(bank = '') {
  const url = bank ? `${FINANCE_API_URL}/saving-products/?bank=${bank}` : `${FINANCE_API_URL}/saving-products/`
  return axios.get(url)
}
