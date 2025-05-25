import axios from 'axios'

const FINANCE_API_URL = 'http://localhost:8000/finances'

// 데이터 저장 요청 함수
export function saveDepositData() {
  return axios.get(`${FINANCE_API_URL}/deposit-products/save/`)
    .then(res => {
      console.log('예금 상품 데이터 저장 완료', res.data)
      return res
    })
    .catch(err => {
      console.error('예금 상품 데이터 저장 오류', err)
      throw err
    })
}

export function saveSavingData() {
  return axios.get(`${FINANCE_API_URL}/saving-products/save/`)
    .then(res => {
      console.log('적금 상품 데이터 저장 완료', res.data)
      return res
    })
    .catch(err => {
      console.error('적금 상품 데이터 저장 오류', err)
      throw err
    })
}

// 전체 은행 목록 조회
export function fetchBanks() {
  return axios.get(`${FINANCE_API_URL}/banks/`)
}

// 예금 상품 조회 (은행 필터 적용 가능)
export function fetchDepositProducts(bank = '') {
  return saveDepositData().then(() => {
    const url = bank ? `${FINANCE_API_URL}/deposit-products/?bank=${bank}` : `${FINANCE_API_URL}/deposit-products/`
    return axios.get(url)
  })
}

// 적금 상품 조회 (은행 필터 적용 가능)
export function fetchSavingProducts(bank = '') {
  return saveSavingData().then(() => {
    const url = bank ? `${FINANCE_API_URL}/saving-products/?bank=${bank}` : `${FINANCE_API_URL}/saving-products/`
    return axios.get(url)
  })
}
