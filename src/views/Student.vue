<template>
  <div class="app-container">
    <!-- 顶部导航栏 -->
    <header class="top-nav">
      <div class="logo-section">
        <span class="logo-icon float-animation">
          <el-icon :size="28"><Reading /></el-icon>
        </span>
        <h1 class="app-title gold-text">综测服务智能体</h1>
      </div>
      <div class="nav-right">
        <span class="user-info-nav">
          <el-icon :size="18"><UserFilled /></el-icon>
          <span>{{ currentUser.name }} · {{ currentUser.grade }}</span>
        </span>
        <el-button text class="logout-btn" @click="handleLogout">
          <el-icon><SwitchButton /></el-icon>
          退出
        </el-button>
      </div>
    </header>

    <!-- 统计卡片区域 -->
    <section class="stats-cards">
      <el-row :gutter="20" class="card-row">
        <el-col :xs="24" :sm="12" :md="12" :lg="6" class="card-col">
          <div class="stat-card card-hover">
            <div class="chinese-corner top-left"></div>
            <div class="chinese-corner top-right"></div>
            <div class="chinese-corner bottom-left"></div>
            <div class="chinese-corner bottom-right"></div>
            <div class="card-header">
              <span class="card-icon icon-new pulse-glow">
                <el-icon :size="18"><Notification /></el-icon>
              </span>
              <span class="card-title">近3日新增活动</span>
            </div>
            <div class="card-content">
              <div class="card-big-text count-up">{{ stats.newCount }} <span class="unit">场</span></div>
              <div class="card-list scrollable" v-if="stats.newList.length > 0">
                <div class="card-list-item" v-for="item in stats.newList.slice(0, 3)" :key="item.id">
                  <span class="item-name">{{ item.title }}</span>
                  <span class="item-score">{{ item.category }}类 +{{ item.score }}</span>
                </div>
              </div>
              <div class="card-empty" v-else>暂无新活动</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :md="12" :lg="6" class="card-col">
          <div class="stat-card card-hover">
            <div class="chinese-corner top-left"></div>
            <div class="chinese-corner top-right"></div>
            <div class="chinese-corner bottom-left"></div>
            <div class="chinese-corner bottom-right"></div>
            <div class="card-header">
              <span class="card-icon icon-deadline">
                <el-icon :size="18"><Clock /></el-icon>
              </span>
              <span class="card-title">即将截止活动</span>
            </div>
            <div class="card-content">
              <div class="card-big-text count-up">{{ stats.deadlineCount }} <span class="unit">场</span></div>
              <div class="card-list scrollable" v-if="stats.deadlineList.length > 0">
                <div class="card-list-item" v-for="item in stats.deadlineList.slice(0, 3)" :key="item.id">
                  <span class="item-name">{{ item.title }}</span>
                  <span class="item-score deadline-text" :data-urgent="item.hoursLeft < 12 ? 'true' : item.hoursLeft < 24 ? 'warn' : 'normal'">
                    {{ item.category }}类 +{{ item.score }} | 剩余{{ item.hoursLeft }}h
                  </span>
                </div>
              </div>
              <div class="card-empty" v-else>暂无即将截止的活动</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :md="12" :lg="6" class="card-col">
          <div class="stat-card card-hover">
            <div class="chinese-corner top-left"></div>
            <div class="chinese-corner top-right"></div>
            <div class="chinese-corner bottom-left"></div>
            <div class="chinese-corner bottom-right"></div>
            <div class="card-header">
              <span class="card-icon icon-recommend breathe">
                <el-icon :size="18"><StarFilled /></el-icon>
              </span>
              <span class="card-title">综测活动建议</span>
            </div>
            <div class="card-content">
              <div class="recommend-priority gold-text">{{ stats.recommendPriority }}类优先</div>
              <div class="recommend-reason">{{ stats.recommendReason }}</div>
              <div class="card-list scrollable" v-if="stats.recommendList.length > 0">
                <div class="card-list-item clickable" v-for="item in stats.recommendList.slice(0, 3)" :key="item.id" @click="sendQuickQuestion(`帮我看看${item.title}`)">
                  <span class="item-name">{{ item.title }}</span>
                  <span class="item-score">{{ item.category }}类 +{{ item.score }}</span>
                </div>
              </div>
              <div class="card-empty" v-else>你的综测分数已达标，继续保持！</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :md="12" :lg="6" class="card-col">
          <div class="stat-card card-hover">
            <div class="chinese-corner top-left"></div>
            <div class="chinese-corner top-right"></div>
            <div class="chinese-corner bottom-left"></div>
            <div class="chinese-corner bottom-right"></div>
            <div class="card-header">
              <span class="card-icon icon-reminder">
                <el-icon :size="18"><Bell /></el-icon>
              </span>
              <span class="card-title">活动提醒</span>
            </div>
            <div class="card-content">
              <div class="card-big-text count-up">{{ stats.reminderCount }} <span class="unit">条</span></div>
              <div class="card-list scrollable" v-if="stats.reminderList.length > 0">
                <div class="card-list-item" v-for="item in stats.reminderList.slice(0, 3)" :key="item.id">
                  <span class="item-name">
                    {{ item.name }}
                    <el-tag v-if="item.isOral" size="small" type="info" class="oral-tag">口头</el-tag>
                  </span>
                  <span class="item-time">{{ item.eventTime }}</span>
                </div>
              </div>
              <div class="card-empty" v-else>暂无活动提醒，在对话中说帮我设置提醒即可</div>
            </div>
          </div>
        </el-col>
      </el-row>
    </section>

    <!-- 主体区域：左侧仪表盘 + 右侧对话 -->
    <main class="main-content">
      <!-- 左侧仪表盘 -->
      <aside class="dashboard-panel">
        <!-- 用户信息 -->
        <div class="user-info glow-border">
          <div class="user-avatar">
            <el-avatar :size="64" class="avatar-custom">
              {{ currentUser.name?.charAt(0) }}
            </el-avatar>
          </div>
          <div class="user-detail">
            <h3 class="user-name">{{ currentUser.name }}</h3>
            <p class="user-major">{{ currentUser.grade }} · {{ currentUser.major }}</p>
          </div>
        </div>

        <!-- 分数进度 -->
        <div class="score-section">
          <h4 class="section-title">
            <el-icon class="section-title-icon"><TrendCharts /></el-icon>
            综测分数
          </h4>
          <div class="score-item" v-for="score in scoreItems" :key="score.name">
            <div class="score-label">
              <span class="score-name">{{ score.name }}</span>
              <span class="score-value">{{ score.current }}<span class="score-max">/100</span></span>
            </div>
            <div class="progress-wrapper">
              <el-progress
                :percentage="score.current"
                :color="score.color"
                :stroke-width="12"
                :show-text="false"
                class="score-progress"
              />
            </div>
          </div>

          <!-- 总分卡片 -->
          <div class="total-score-card pattern-border">
            <div class="total-row">
              <span class="total-label">总分</span>
              <span class="total-value gold-text">{{ currentUser.totalScore }}</span>
            </div>
            <div class="total-row target-row">
              <span class="total-label">目标</span>
              <span class="total-value target editable" @click="openTargetEdit" title="点击修改目标分数">
                {{ currentUser.targetScore }}
                <el-icon class="edit-icon"><EditPen /></el-icon>
              </span>
            </div>
            <div class="total-row gap-row">
              <span class="total-label">缺口</span>
              <span class="total-value gap">{{ currentUser.gap }}</span>
            </div>
          </div>

          <!-- 目标分数编辑弹窗 -->
          <el-dialog v-model="showTargetEdit" title="修改目标分数" width="360px" :close-on-click-modal="false" :key="dialogKey">
            <div class="target-edit-content">
              <el-input-number v-model="editTargetValue" :min="1" :max="100" controls-position="right" size="large" />
              <span class="target-edit-hint">（满分 100 分）</span>
            </div>
            <template #footer>
              <el-button @click="showTargetEdit = false">取消</el-button>
              <el-button type="primary" @click="saveTargetScore">保存</el-button>
            </template>
          </el-dialog>
        </div>

        <!-- 兴趣标签 -->
        <div class="interest-section">
          <h4 class="section-title">
            <el-icon class="section-title-icon"><Collection /></el-icon>
            兴趣标签
          </h4>
          <div class="tag-list">
            <el-tag v-for="tag in currentUser.interests" :key="tag" class="interest-tag" effect="plain">
              {{ tag }}
            </el-tag>
          </div>
        </div>

        <!-- 快捷提问 -->
        <div class="quick-questions">
          <h4 class="section-title">
            <el-icon class="section-title-icon"><ChatDotSquare /></el-icon>
            快捷提问
          </h4>
          <div class="question-buttons">
            <el-button
              v-for="q in quickQuestions"
              :key="q.text"
              class="question-btn"
              @click="sendQuickQuestion(q.text)"
            >
              {{ q.text }}
            </el-button>
          </div>
        </div>
      </aside>

      <!-- 右侧AI对话区 -->
      <section class="chat-panel">
        <div class="chat-messages" ref="chatMessagesRef">
          <div v-for="(msg, index) in chatMessages" :key="index" :class="['message', msg.role]">
            <div class="message-avatar">
              <el-icon v-if="msg.role === 'ai'" :size="20" :class="{ 'avatar-spinning': aiLoading && index === chatMessages.length - 1 }"><Service /></el-icon>
              <el-icon v-else :size="20"><UserFilled /></el-icon>
            </div>
            <div class="message-content">
              <div class="message-text" v-if="!msg.loading" v-html="formatMessage(msg.text)"></div>
              <div v-else class="loading-dots">
                <span></span><span></span><span></span>
              </div>
            </div>
          </div>
        </div>
        <div class="chat-input">
          <el-input
            v-model="inputMessage"
            placeholder="输入你的问题..."
            @keyup.enter="sendMessage"
            class="input-field"
          >
            <template #append>
              <el-button @click="sendMessage" type="primary" class="send-btn">
                <span class="send-text">发送</span>
                <span class="send-icon">→</span>
              </el-button>
            </template>
          </el-input>
        </div>
      </section>
    </main>

    <!-- 底部提醒列表 -->
    <section class="reminder-list-section">
      <h3 class="section-title">
        <el-icon class="section-title-icon"><Bell /></el-icon>
        我的活动提醒
      </h3>
      <el-table :data="reminderList" stripe style="width: 100%" class="reminder-table">
        <el-table-column prop="activityName" label="活动名称" width="200">
          <template #default="{ row }">
            {{ row.activityName }}
            <el-tag v-if="!row.isDbActivity" size="small" type="info" class="oral-tag">口头</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="eventTime" label="活动时间" width="140" />
        <el-table-column prop="remindAt" label="提醒时间" width="140" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.isReminded ? 'info' : 'success'" size="small">
              {{ row.isReminded ? '已提醒' : '待提醒' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="100">
          <template #default="{ row }">
            <el-button type="danger" size="small" @click="cancelReminder(row.id)">取消</el-button>
          </template>
        </el-table-column>
      </el-table>
    </section>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import MarkdownIt from 'markdown-it'
import {
  Reading,
  Notification,
  Clock,
  Bell,
  TrendCharts,
  Collection,
  Service,
  UserFilled,
  ChatDotSquare,
  StarFilled,
  SwitchButton,
  EditPen
} from '@element-plus/icons-vue'

const router = useRouter()

const handleLogout = () => {
  localStorage.removeItem('studentInfo')
  router.push('/')
  ElMessage.info('已退出登录')
}

const loadUserInfo = () => {
  const info = localStorage.getItem('studentInfo')
  return info ? JSON.parse(info) : null
}

const userInfo = ref(loadUserInfo() || {})
const isAdmin = userInfo.value.role === 2

const currentUser = computed(() => {
  const total = userInfo.value.totalScore ?? (
    ((userInfo.value.scoreA ?? 65) * 0.35 + (userInfo.value.scoreB ?? 50) * 0.30 + (userInfo.value.scoreC ?? 12) * 0.20 + (userInfo.value.scoreD ?? 20) * 0.15).toFixed(2)
  )
  const target = userInfo.value.scoreTarget ?? 100
  return {
    id: userInfo.value.studentId || '2024001',
    name: userInfo.value.name || '学生',
    grade: userInfo.value.grade || '大二',
    major: '计科',
    scoreA: userInfo.value.scoreA ?? 65,
    scoreB: userInfo.value.scoreB ?? 50,
    scoreC: userInfo.value.scoreC ?? 12,
    scoreD: userInfo.value.scoreD ?? 20,
    totalScore: Number(total),
    targetScore: target,
    gap: Math.max(0, target - Number(total)).toFixed(2),
    interests: userInfo.value.interests || ['D类实践', 'B类竞赛'],
    role: userInfo.value.role || 1
  }
})

const scoreItems = computed(() => [
  { name: 'A 思想品德', current: currentUser.value.scoreA, color: '#f59e0b' },
  { name: 'B 科学文化', current: currentUser.value.scoreB, color: '#10b981' },
  { name: 'C 身体心理', current: currentUser.value.scoreC, color: '#3b82f6' },
  { name: 'D 劳动实践', current: currentUser.value.scoreD, color: '#d97706' }
])

const API_BASE = 'http://localhost:8000/api'

const stats = ref({
  newCount: 0,
  newList: [],
  deadlineCount: 0,
  deadlineList: [],
  recommendPriority: 'B',
  recommendReason: '',
  recommendList: [],
  reminderCount: 0,
  reminderList: []
})

const reminderList = ref([])

const loadStats = async () => {
  try {
    const studentId = currentUser.value.id
    const overviewRes = await fetch(`${API_BASE}/stats/overview?student_id=${studentId}`)
    if (overviewRes.ok) {
      const overview = await overviewRes.json()
      stats.value = {
        newCount: overview.cards.recent_count,
        newList: overview.cards.recent_items.map((item, i) => ({ id: i, title: item.title, category: item.category, score: item.score_value })),
        deadlineCount: overview.cards.upcoming_count,
        deadlineList: overview.cards.upcoming_items.map((item, i) => ({
          id: i,
          title: item.title,
          category: overview.cards.suggestion_category,
          score: item.score_value || 5,
          hoursLeft: item.hours_left
        })),
        recommendPriority: overview.cards.suggestion_category,
        recommendReason: `${overview.cards.suggestion_category}类当前分数较低，建议优先提升`,
        recommendList: overview.cards.suggestion_items.map((item, i) => ({ id: i, title: item.title, category: overview.cards.suggestion_category, score: item.score_value })),
        reminderCount: overview.cards.reminder_count,
        reminderList: overview.cards.reminder_items.map((item, i) => ({ id: i, name: item.activity_name, eventTime: formatEventTime(item.event_time), isOral: false }))
      }
    }

    const reminderRes = await fetch(`${API_BASE}/tools/reminders?student_id=${studentId}`)
    if (reminderRes.ok) {
      const reminders = await reminderRes.json()
      reminderList.value = reminders.map(r => ({
        id: r.id,
        activityName: r.activity_name,
        eventTime: formatEventTime(r.event_time),
        remindAt: formatEventTime(r.remind_at),
        isDbActivity: true,
        isReminded: r.is_reminded
      }))
    }
  } catch (err) {
    console.error('加载统计数据失败:', err)
  }
}

const quickQuestions = [
  { text: '帮我规划' },
  { text: '查D类活动' },
  { text: '我的分数' },
  { text: '综测规则' },
  { text: '设置提醒' }
]

const chatMessages = ref([
  { role: 'ai', text: `你好${currentUser.value.name}！你目前总分**${currentUser.value.totalScore}**分（目标${currentUser.value.targetScore}分）。权重占比：A类35%、B类30%、C类20%、D类15%。你可以问我活动查询、分数分析、综测规则等问题。` }
])

const inputMessage = ref('')
const chatMessagesRef = ref(null)
const aiLoading = ref(false)

const showTargetEdit = ref(false)
const editTargetValue = ref(100)
const dialogKey = ref(0)

const conversationId = ref('')

const sendMessage = async () => {
  if (!inputMessage.value.trim()) return

  const userMsg = inputMessage.value
  chatMessages.value.push({ role: 'user', text: userMsg })
  inputMessage.value = ''
  scrollToBottom()

  const loadingMsgIndex = chatMessages.value.length
  chatMessages.value.push({ role: 'ai', text: '', loading: true })
  aiLoading.value = true
  scrollToBottom()

  try {
    const studentId = currentUser.value.id
    const res = await fetch(`${API_BASE}/dify/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        query: userMsg,
        student_id: studentId,
        student_name: currentUser.value.name,
        grade: currentUser.value.grade,
        score_a: currentUser.value.scoreA,
        score_b: currentUser.value.scoreB,
        score_c: currentUser.value.scoreC,
        score_d: currentUser.value.scoreD,
        total_score: currentUser.value.totalScore,
        target_score: currentUser.value.targetScore,
        intersets: currentUser.value.interests.join(','),
        conversation_id: conversationId.value || '',
      }),
    })

    if (!res.ok) {
      const errorData = await res.json().catch(() => ({}))
      throw new Error(errorData.detail || `请求失败: ${res.status}`)
    }

    const data = await res.json()
    conversationId.value = data.conversation_id

    if (data.answer && (
      data.answer.includes('设置成功') || 
      data.answer.includes('提醒设置成功') || 
      data.answer.includes('已为你设置') ||
      data.answer.includes('已为您设置')
    )) {
      setTimeout(() => {
        refreshReminders()
      }, 500)
    }

    chatMessages.value[loadingMsgIndex].loading = false
    const aiMsgIndex = loadingMsgIndex

    const fullText = data.answer
    let charIndex = 0
    const typingSpeed = 30

    const typeWriter = () => {
      if (charIndex < fullText.length) {
        chatMessages.value[aiMsgIndex].text += fullText[charIndex]
        charIndex++
        scrollToBottom()
        setTimeout(typeWriter, typingSpeed)
      } else {
        aiLoading.value = false
      }
    }
    typeWriter()
  } catch (err) {
    console.error('Dify 调用失败:', err)
    aiLoading.value = false
    chatMessages.value[loadingMsgIndex].loading = false
    chatMessages.value[loadingMsgIndex].text = `抱歉，智能体暂时无法响应：${err.message}`
  }

  scrollToBottom()
}

const sendQuickQuestion = (text) => {
  inputMessage.value = text
  sendMessage()
}

const scrollToBottom = () => {
  nextTick(() => {
    if (chatMessagesRef.value) {
      chatMessagesRef.value.scrollTop = chatMessagesRef.value.scrollHeight
    }
  })
}

const md = new MarkdownIt({ html: true, linkify: true, breaks: true })
const formatMessage = (text) => {
  return md.render(text || '')
}

const cancelReminder = async (id) => {
  try {
    const res = await fetch(`${API_BASE}/tools/reminders/${id}`, { method: 'DELETE' })
    if (res.ok) {
      reminderList.value = reminderList.value.filter(r => r.id !== id)
      stats.value.reminderCount = reminderList.value.length
      stats.value.reminderList = reminderList.value.slice(0, 2).map(r => ({
        id: r.id,
        name: r.activityName,
        eventTime: r.eventTime,
        isOral: !r.isDbActivity
      }))
      ElMessage.success('已取消提醒')
    }
  } catch (err) {
    console.error('取消提醒失败:', err)
    ElMessage.error('取消提醒失败')
  }
}

const refreshReminders = async () => {
  try {
    const studentId = currentUser.value.id
    const reminderRes = await fetch(`${API_BASE}/tools/reminders?student_id=${studentId}`)
    if (reminderRes.ok) {
      const reminders = await reminderRes.json()
      reminderList.value = reminders.map(r => ({
        id: r.id,
        activityName: r.activity_name,
        eventTime: formatEventTime(r.event_time),
        remindAt: formatEventTime(r.remind_at),
        isDbActivity: true,
        isReminded: r.is_reminded
      }))
      stats.value.reminderCount = reminderList.value.length
      stats.value.reminderList = reminderList.value.slice(0, 2).map(r => ({
        id: r.id,
        name: r.activityName,
        eventTime: r.eventTime,
        isOral: false
      }))
    }
  } catch (err) {
    console.error('刷新提醒列表失败:', err)
  }
}

const saveTargetScore = async () => {
  try {
    const studentId = currentUser.value.id
    const res = await fetch(`${API_BASE}/tools/user-profile?student_id=${studentId}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ score_target: editTargetValue.value })
    })
    if (res.ok) {
      const info = JSON.parse(localStorage.getItem('studentInfo') || '{}')
      info.scoreTarget = editTargetValue.value
      localStorage.setItem('studentInfo', JSON.stringify(info))
      Object.assign(userInfo.value, JSON.parse(localStorage.getItem('studentInfo') || '{}'))
      showTargetEdit.value = false
      dialogKey.value++
      ElMessage.success('目标分数已更新')
    } else {
      ElMessage.error('更新失败')
    }
  } catch (err) {
    console.error('保存目标分数失败:', err)
    ElMessage.error('保存失败')
  }
}

const openTargetEdit = () => {
  editTargetValue.value = currentUser.value.targetScore
  showTargetEdit.value = true
}

const formatEventTime = (isoStr) => {
  if (!isoStr) return ''
  const d = new Date(isoStr)
  return `${String(d.getMonth() + 1).padStart(2, '0')}/${String(d.getDate()).padStart(2, '0')} ${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`
}

onMounted(() => {
  loadStats()
  refreshReminders()
})
</script>

<style scoped>
.app-container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 24px;
  min-height: 100vh;
}

/* ===== 顶部导航 ===== */
.top-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 32px;
  background: linear-gradient(135deg, #0f1923 0%, #1a2f45 50%, #1e3a5f 100%);
  border-radius: 16px;
  margin-bottom: 24px;
  box-shadow: 0 6px 28px rgba(15, 25, 35, 0.3);
  border: 1px solid rgba(255, 255, 255, 0.08);
  position: relative;
}

.top-nav::before {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: 16px;
  padding: 1px;
  background: linear-gradient(135deg, rgba(212, 165, 116, 0.3), transparent, rgba(212, 165, 116, 0.3));
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  pointer-events: none;
}

.logo-section {
  display: flex;
  align-items: center;
  gap: 14px;
  position: relative;
  z-index: 1;
}

.logo-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 46px;
  height: 46px;
  background: linear-gradient(135deg, rgba(212, 165, 116, 0.3), rgba(37, 99, 235, 0.3));
  border-radius: 12px;
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.15);
}

.app-title {
  color: #ffffff;
  font-size: 22px;
  font-weight: 700;
  letter-spacing: 2px;
}

.nav-right {
  display: flex;
  align-items: center;
  gap: 18px;
  position: relative;
  z-index: 1;
}

.user-info-nav {
  display: flex;
  align-items: center;
  gap: 10px;
  color: rgba(255, 255, 255, 0.9);
  font-size: 14px;
  padding: 8px 18px;
  background: rgba(255, 255, 255, 0.08);
  border-radius: 10px;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.user-info-nav:hover {
  transform: scale(1.05);
  background: rgba(255, 255, 255, 0.12);
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.2);
}

.logout-btn {
  color: rgba(255, 255, 255, 0.7);
  font-size: 14px;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.logout-btn:hover {
  color: #ffffff;
  background: rgba(255, 255, 255, 0.15);
  border-radius: 10px;
  transform: scale(1.05);
}

/* ===== 统计卡片 ===== */
.stats-cards {
  margin-bottom: 24px;
}

.card-row {
  margin: 0 -10px;
}

.card-col {
  padding: 0 10px;
  margin-bottom: 20px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.98);
  border-radius: 20px;
  padding: 24px 20px;
  min-height: 170px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06), 0 0 0 1px rgba(0, 0, 0, 0.03);
  border: 1px solid rgba(0, 0, 0, 0.06);
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
  position: relative;
  overflow: hidden;
}

.stat-card::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(212, 165, 116, 0.08), transparent);
  opacity: 0;
  transition: opacity 0.4s ease;
  pointer-events: none;
}

.stat-card:hover {
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.15), 0 8px 20px rgba(212, 165, 116, 0.15);
  border-color: #d4a574;
  transform: translateY(-8px) scale(1.03);
  z-index: 2;
}

.stat-card:hover::before {
  opacity: 1;
}

.stat-card:hover .card-icon {
  transform: scale(1.1) rotate(-5deg);
}

.card-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: 12px;
  flex-shrink: 0;
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.card-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}

.card-icon.icon-new {
  background: linear-gradient(135deg, #fef3c7, #fde68a);
  color: #d97706;
}

.card-icon.icon-deadline {
  background: linear-gradient(135deg, #fee2e2, #fecaca);
  color: #dc2626;
}

.card-icon.icon-recommend {
  background: linear-gradient(135deg, #d1fae5, #a7f3d0);
  color: #059669;
}

.card-icon.icon-reminder {
  background: linear-gradient(135deg, #dbeafe, #bfdbfe);
  color: #2563eb;
}

.card-title {
  font-size: 14px;
  color: #475569;
  font-weight: 600;
}

.card-big-text {
  font-size: 40px;
  font-weight: 800;
  color: #0f172a;
  margin-bottom: 12px;
  letter-spacing: -2px;
  font-variant-numeric: tabular-nums;
}

.card-big-text .unit {
  font-size: 16px;
  font-weight: 500;
  color: #94a3b8;
  margin-left: 6px;
  letter-spacing: 0;
}

.card-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.card-list.scrollable {
  max-height: 110px;
  overflow-y: auto;
}

.card-list.scrollable::-webkit-scrollbar { width: 4px; }
.card-list.scrollable::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 2px; }

.card-list-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 14px;
  background: #f8fafc;
  border-radius: 10px;
  font-size: 13px;
  border-left: 3px solid transparent;
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
  transform-origin: left center;
}

.card-list-item:hover {
  background: #f1f5f9;
  border-left-color: #2563eb;
  transform: scale(1.04) translateX(4px);
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.15);
}

.card-list-item.clickable {
  cursor: pointer;
}

.item-name {
  color: #0f172a;
  font-weight: 500;
}

.item-score {
  color: #64748b;
  font-size: 12px;
  font-weight: 500;
}

.deadline-text[data-urgent="true"] {
  color: #dc2626;
  font-weight: 700;
}

.deadline-text[data-urgent="warn"] {
  color: #d97706;
  font-weight: 600;
}

.card-empty {
  color: #94a3b8;
  font-size: 13px;
  text-align: center;
  padding: 16px 0;
}

.recommend-priority {
  font-size: 22px;
  font-weight: 800;
  margin-bottom: 6px;
}

.recommend-reason {
  font-size: 12px;
  color: #64748b;
  margin-bottom: 16px;
  line-height: 1.6;
}

.oral-tag {
  margin-left: 8px;
}

.item-time {
  font-size: 12px;
  color: #94a3b8;
}

/* ===== 主体区域 ===== */
.main-content {
  display: grid;
  grid-template-columns: 340px 1fr;
  gap: 24px;
  margin-bottom: 24px;
  height: 620px;
}

@media (max-width: 1024px) {
  .main-content {
    grid-template-columns: 1fr;
  }
}

/* ===== 左侧仪表盘 ===== */
.dashboard-panel {
  background: rgba(255, 255, 255, 0.98);
  border-radius: 20px;
  padding: 28px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.06);
  height: 100%;
  overflow-y: auto;
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.dashboard-panel:hover {
  box-shadow: 0 12px 36px rgba(0, 0, 0, 0.1);
  transform: translateY(-2px);
}

.dashboard-panel::-webkit-scrollbar { width: 6px; }
.dashboard-panel::-webkit-scrollbar-thumb {
  background: #cbd5e1;
  border-radius: 3px;
  transition: background 0.3s ease;
}
.dashboard-panel::-webkit-scrollbar-thumb:hover {
  background: #94a3b8;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 18px;
  padding-bottom: 24px;
  border-bottom: 1px solid #f1f5f9;
  margin-bottom: 24px;
  border-radius: 16px;
  padding: 20px;
  background: linear-gradient(135deg, #fafbfc, #f5f7fa);
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
  position: relative;
  overflow: hidden;
}

.user-info::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(37, 99, 235, 0.06), transparent);
  opacity: 0;
  transition: opacity 0.4s ease;
  pointer-events: none;
}

.user-info:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.08), 0 4px 12px rgba(37, 99, 235, 0.15);
}

.user-info:hover::before {
  opacity: 1;
}

.user-info:hover .avatar-custom {
  transform: scale(1.08);
}

.user-avatar {
  flex-shrink: 0;
}

.avatar-custom {
  background: linear-gradient(135deg, #1e3a5f 0%, #2563eb 100%) !important;
  font-weight: 700;
  font-size: 26px;
  box-shadow: 0 6px 16px rgba(30, 58, 95, 0.25);
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.user-name {
  font-size: 22px;
  font-weight: 700;
  color: #0f172a;
  margin-bottom: 6px;
}

.user-major {
  font-size: 14px;
  color: #94a3b8;
}

.score-section {
  margin-bottom: 24px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 16px;
  font-weight: 700;
  color: #0f172a;
  margin-bottom: 20px;
}

.section-title-icon {
  color: #64748b;
}

.score-item {
  margin-bottom: 16px;
}

.score-label {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

.score-name {
  font-size: 14px;
  color: #64748b;
  font-weight: 500;
}

.score-value {
  font-size: 15px;
  font-weight: 700;
  color: #0f172a;
  font-variant-numeric: tabular-nums;
}

.score-max {
  font-weight: 400;
  color: #94a3b8;
  font-size: 13px;
}

.progress-wrapper {
  position: relative;
  overflow: hidden;
  border-radius: 8px;
}

.score-progress {
  height: 12px;
}

.score-progress :deep(.el-progress-bar__outer) {
  background: #f1f5f9;
  border-radius: 8px;
  overflow: hidden;
}

.score-progress :deep(.el-progress-bar__inner) {
  border-radius: 8px;
  transition: width 0.8s cubic-bezier(0.4, 0, 0.2, 1);
}

.total-score-card {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
  border-radius: 16px;
  padding: 20px;
  margin-top: 20px;
  border: 1px solid #e2e8f0;
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
  position: relative;
  overflow: hidden;
}

.total-score-card::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(212, 165, 116, 0.1), transparent);
  opacity: 0;
  transition: opacity 0.4s ease;
  pointer-events: none;
}

.total-score-card:hover {
  transform: translateY(-4px) scale(1.02);
  box-shadow: 0 14px 36px rgba(212, 165, 116, 0.2), 0 6px 16px rgba(0, 0, 0, 0.06);
  border-color: #d4a574;
}

.total-score-card:hover::before {
  opacity: 1;
}

.total-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 0;
}

.total-label {
  font-size: 15px;
  font-weight: 500;
  color: #64748b;
}

.total-value {
  font-size: 24px;
  font-weight: 800;
  color: #0f172a;
  font-variant-numeric: tabular-nums;
}

.total-value.target {
  color: #059669;
}

.total-value.target.editable {
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.total-value.target.editable:hover {
  color: #2563eb;
  transform: scale(1.06);
}

.edit-icon {
  font-size: 16px;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.total-value.target.editable:hover .edit-icon {
  opacity: 1;
}

.total-value.gap {
  color: #d97706;
}

.gap-row {
  border-top: 1px solid #e2e8f0;
  margin-top: 8px;
  padding-top: 8px;
}

.interest-section {
  margin-bottom: 24px;
  padding-bottom: 24px;
  border-bottom: 1px solid #f1f5f9;
}

.tag-list {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.interest-tag {
  font-size: 13px;
  border-radius: 10px;
  padding: 6px 16px;
  background: #f1f5f9;
  border-color: #e2e8f0;
  color: #475569;
  font-weight: 500;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.interest-tag:hover {
  background: #eff6ff;
  border-color: #93c5fd;
  color: #2563eb;
}

.quick-questions .section-title {
  margin-bottom: 14px;
}

.question-buttons {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.question-btn {
  width: 100%;
  text-align: left;
  justify-content: flex-start;
  padding: 12px 18px;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  background: #fafbfc;
  font-size: 14px;
  color: #475569;
  font-weight: 500;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  transform-origin: left center;
  position: relative;
  overflow: hidden;
}

.question-btn::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(37, 99, 235, 0.08), transparent);
  opacity: 0;
  transition: opacity 0.35s ease;
  pointer-events: none;
}

.question-btn:hover {
  border-color: #2563eb;
  color: #2563eb;
  background: #eff6ff;
  transform: scale(1.05) translateX(8px);
  box-shadow: 0 10px 30px rgba(37, 99, 235, 0.25), 0 4px 12px rgba(37, 99, 235, 0.1);
  z-index: 2;
}

.question-btn:hover::before {
  opacity: 1;
}

/* ===== 右侧对话区 ===== */
.chat-panel {
  background: rgba(255, 255, 255, 0.98);
  border-radius: 20px;
  display: flex;
  flex-direction: column;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.06);
  height: 100%;
  overflow: hidden;
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.chat-panel:hover {
  box-shadow: 0 16px 44px rgba(0, 0, 0, 0.12);
  transform: translateY(-2px);
}

.chat-messages {
  flex: 1;
  padding: 24px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 20px;
  background: linear-gradient(180deg, #fafbfc 0%, #ffffff 30%);
}

.chat-messages::-webkit-scrollbar { width: 6px; }
.chat-messages::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 3px; }
.chat-messages::-webkit-scrollbar-thumb:hover { background: #94a3b8; }

.message {
  display: flex;
  gap: 14px;
  max-width: 85%;
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.message:hover {
  transform: scale(1.02);
}

.message.ai {
  align-self: flex-start;
}

.message.user {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.message-avatar {
  width: 42px;
  height: 42px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.message:hover .message-avatar {
  transform: scale(1.1);
}

.message.ai .message-avatar {
  background: linear-gradient(135deg, #dbeafe, #bfdbfe);
  color: #2563eb;
}

.avatar-spinning {
  animation: spin 1.5s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

.loading-dots {
  display: flex;
  gap: 6px;
  padding: 8px 0;
}

.loading-dots span {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #2563eb;
  animation: dotPulse 1.4s ease-in-out infinite;
}

.loading-dots span:nth-child(2) { animation-delay: 0.2s; }
.loading-dots span:nth-child(3) { animation-delay: 0.4s; }

@keyframes dotPulse {
  0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; }
  40% { transform: scale(1); opacity: 1; }
}

.message.user .message-avatar {
  background: linear-gradient(135deg, #e2e8f0, #cbd5e1);
  color: #475569;
}

.message-content {
  padding: 14px 18px;
  border-radius: 16px;
  line-height: 1.7;
  font-size: 14px;
  max-width: calc(100% - 56px);
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
  position: relative;
  overflow: hidden;
}

.message.ai .message-content {
  background: #f1f5f9;
  color: #1e293b;
  border-bottom-left-radius: 6px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
}

.message.user .message-content {
  background: linear-gradient(135deg, #2563eb, #1d4ed8);
  color: #ffffff;
  border-bottom-right-radius: 6px;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
}

.message.ai:hover .message-content {
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08), 0 4px 12px rgba(37, 99, 235, 0.1);
}

.message.user:hover .message-content {
  box-shadow: 0 10px 28px rgba(37, 99, 235, 0.4);
}

.chat-input {
  padding: 20px 24px;
  border-top: 1px solid #f1f5f9;
  background: #ffffff;
}

.chat-input :deep(.el-input__wrapper) {
  border-radius: 14px;
  padding: 10px 16px;
  box-shadow: none;
  border: 2px solid #e2e8f0;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.chat-input :deep(.el-input__wrapper:hover) {
  border-color: #2563eb;
  transform: scale(1.02);
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.12);
}

.chat-input :deep(.el-input__wrapper.is-focus) {
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.15), 0 6px 18px rgba(37, 99, 235, 0.1);
  transform: scale(1.02);
}

.send-btn {
  background: linear-gradient(135deg, #1e3a5f, #2563eb);
  border: none;
  border-radius: 0 14px 14px 0;
  font-weight: 600;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  display: flex;
  align-items: center;
  gap: 6px;
}

.send-btn:hover {
  background: linear-gradient(135deg, #2563eb, #1d4ed8);
  transform: scale(1.1);
  box-shadow: 0 8px 22px rgba(37, 99, 235, 0.45);
}

.send-text {
  font-size: 14px;
}

.send-icon {
  font-size: 16px;
  transition: transform 0.3s ease;
}

.send-btn:hover .send-icon {
  transform: translateX(3px);
}

/* ===== 底部提醒列表 ===== */
.reminder-list-section {
  background: rgba(255, 255, 255, 0.98);
  border-radius: 20px;
  padding: 28px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.06);
}

.reminder-list-section .section-title {
  margin-bottom: 20px;
}

.reminder-table {
  border-radius: 14px;
  overflow: hidden;
}

.reminder-table :deep(.el-table__header-wrapper th) {
  background: #f8fafc;
  font-weight: 600;
  color: #5a6d7e;
  border-bottom: 2px solid #e2e8f0;
  font-size: 13px;
}

.reminder-table :deep(.el-table__body-wrapper td) {
  color: #334155;
  font-size: 13px;
}

.reminder-table :deep(.el-table--striped .el-table__body tr.el-table__row--striped td) {
  background: #fafbfc;
}

.reminder-table :deep(.el-table__body-wrapper tr:hover td) {
  background: #f1f5f9;
}

/* 目标分数编辑弹窗 */
.target-edit-content {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
  padding: 24px 0;
}

.target-edit-hint {
  font-size: 14px;
  color: #94a3b8;
}
</style>