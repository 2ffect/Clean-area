<template>
  <div class="detail-container">
    <h3>{{ policyStore.policy.plcyNm }}</h3>
    <p>{{ policyStore.policy.plcyExplnCn }}</p>
    <p><strong>상세내용:</strong> {{ policyStore.policy.plcySprtCn }}</p>
    <p><strong>정책번호:</strong> {{ policyStore.policy.plcyNo }}</p>
    <p><strong>학력제한:</strong> {{ policyStore.policy.schoolCd }}</p>
    <p><strong>결혼여부:</strong> {{ policyStore.policy.mrgSttsCd }}</p>
    <p><strong>재직여부:</strong> {{ policyStore.policy.jobCd }}</p>
    <p><strong>지원기간:</strong> {{ policyStore.policy.aplyYmD }}</p>
  </div>
  <div v-if="accountStore.isLogin" class="button-group">
  <button 
    class="scrap-button"
    v-if="policyStore.isPolicyScrapped" 
    @click.prevent="onUnscrapPolicy">
    스크랩 취소
  </button>
  <button 
    class="scrap-button"
    v-else 
    @click.prevent="onScrapPolicy"
  >
    스크랩하기
  </button>
</div>

  <div class="back-button">
    <RouterLink v-if ="route.params.policy_keyword == '금리혜택'" :to="{ name: 'finance_policy'}">
      <button>목록으로 돌아가기</button>
    </RouterLink>
    <RouterLink v-else-if="route.params.policy_keyword == '장기미취업청년'" :to="{ name: 'job_policy'}">
      <button>목록으로 돌아가기</button>
    </RouterLink>
    <RouterLink v-else :to="{ name: 'global_policy'}">
      <button>목록으로 돌아가기</button>
    </RouterLink>
  </div>
</template>


<script setup>
  import { onMounted } from 'vue'
  import { useRoute } from 'vue-router'
  import { usePolicyStore } from '@/stores/policy'
  import { useAccountStore } from '@/stores/accounts'
  const route = useRoute()
  const policyStore = usePolicyStore()
  const accountStore = useAccountStore()
  // route.params.policy_id랑 일치하는 정책정보 가져와서 출력

  const onUnscrapPolicy = function(){
    policyStore.unscrapPolicy(route.params.policy_id)
  }

  const onScrapPolicy = function(){
    policyStore.scrapPolicy(route.params.policy_id)
  }
  onMounted(()=>{
    policyStore.getPolicy(route.params.policy_id)
    policyStore.checkIfScrapped(route.params.policy_id)
  })
</script>

<style scoped>
.detail-container {
  max-width: 800px;
  margin: 40px auto;
  padding: 24px;
  background-color: #f8fbff;
  border-radius: 12px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
}

.detail-container h3 {
  font-size: 1.8rem;
  margin-bottom: 16px;
  color: #2c3e50;
}

.detail-container p {
  font-size: 1rem;
  color: #444;
  margin-bottom: 12px;
  line-height: 1.6;
}

.back-button {
  display: flex;
  justify-content: flex-end;
  margin-top: 20px;
}

.back-button button {
  padding: 10px 20px;
  background-color: #4f9fd3;
  border: none;
  border-radius: 8px;
  color: white;
  font-weight: bold;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.back-button button:hover {
  background-color: #3a85b3;
}
.button-group {
  display: flex;
  justify-content: flex-start;
  gap: 12px;
  margin: 20px 0;
}

.scrap-button {
  padding: 10px 20px;
  background-color: #4f9fd3;
  border: none;
  border-radius: 8px;
  color: white;
  font-weight: bold;
  cursor: pointer;
  transition: background-color 0.3s ease;
}

.scrap-button:hover {
  background-color: #3a85b3;
}

</style>
