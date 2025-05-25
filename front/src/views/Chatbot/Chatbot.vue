<template>
  <div class="chatbot-container">
    <div class="messages" ref="messagesContainer">
      <div
        v-for="(msg, idx) in messages"
        :key="idx"
        :class="['message', msg.role]"
      >
        <span>{{ msg.role === 'user' ? '🙋' : '🤖' }}</span>
        <span>{{ msg.content }}</span>
      </div>
      <!-- 스크롤 기준점 -->
      <div ref="bottomRef"></div>
      <div v-if="loading" class="message bot loading">
        <span>🤖</span>
        <span class="skeleton"></span>
      </div>
    </div>
    <form @submit.prevent="handleSend" class="input-area">
      <input
        v-model="input"
        type="text"
        placeholder="질문을 입력하세요"
        :disabled="loading"
        @keydown.enter.exact.prevent="handleSend"
      />
      <button type="submit" :disabled="loading || !input.trim()">전송</button>
    </form>
  </div>
</template>

<script setup>
import { ref, watch, nextTick } from 'vue'
import axios from 'axios'

const messages = ref([])
const input = ref('')
const loading = ref(false)
const bottomRef = ref(null)

const fetchAIResponse = async (userInput) => {
  // 실제 서비스에서는 백엔드 프록시 서버를 통해 호출하세요!
  const apiKey = import.meta.env.VITE_OPENAI_API_KEY
  const endpoint = 'https://api.openai.com/v1/chat/completions'
  const headers = {
    'Content-Type': 'application/json',
    Authorization: `Bearer ${apiKey}`,
  }
  const data = {
    model: 'gpt-3.5-turbo',
    messages: [
      ...messages.value.map((m) => ({
        role: m.role === 'user' ? 'user' : 'assistant',
        content: m.content,
      })),
      { role: 'user', content: userInput },
    ],
  }
  const res = await axios.post(endpoint, data, { headers })
  return res.data.choices[0].message.content
}

const handleSend = async () => {
  if (!input.value.trim() || loading.value) return
  messages.value.push({ role: 'user', content: input.value })
  loading.value = true
  const userInput = input.value
  input.value = ''
  try {
    const aiReply = await fetchAIResponse(userInput)
    messages.value.push({ role: 'bot', content: aiReply })
  } catch (e) {
    messages.value.push({ role: 'bot', content: '오류가 발생했습니다.' })
  } finally {
    loading.value = false
  }
}

// 메시지 추가될 때마다 자동 스크롤
watch(
  messages,
  async () => {
    await nextTick()
    bottomRef.value?.scrollIntoView({ behavior: 'smooth' })
  },
  { deep: true }
)
</script>

<style scoped>
.chatbot-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 6px rgba(0,0,0,0.08);
  padding: 0;
}

.messages {
  flex: 1;
  overflow-y: auto;
  min-height: 0;
  overscroll-behavior: contain;
  margin-bottom: 12px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 16px;
}

.message {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  font-size: 15px;
  padding: 6px 10px;
  border-radius: 8px;
  max-width: 90%;
  word-break: break-all;
}

.message.user {
  align-self: flex-end;
  background: #e6f0ff;
}

.message.bot {
  align-self: flex-start;
  background: #f5f5f5;
}

.input-area {
  display: flex;
  gap: 8px;
  padding: 12px 16px 16px 16px;
  border-top: 1px solid #f0f0f0;
  background: #fff;
}

.input-area input {
  flex: 1;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 10px;
  font-size: 15px;
}

.input-area button {
  background: #0064ff;
  color: #fff;
  border: none;
  border-radius: 8px;
  padding: 0 18px;
  cursor: pointer;
  font-size: 15px;
}

.skeleton {
  display: inline-block;
  width: 80px;
  height: 16px;
  background: linear-gradient(90deg, #eee 25%, #ddd 50%, #eee 75%);
  background-size: 200% 100%;
  animation: loading 1.2s infinite linear;
  border-radius: 4px;
}

@keyframes loading {
  0% {
    background-position: 200% 0;
  }
  100% {
    background-position: -200% 0;
  }
}
</style>
