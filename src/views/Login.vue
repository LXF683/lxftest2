<template>
  <div class="login-page">
    <!-- 装饰背景层 -->
    <div class="bg-decoration">
      <!-- 水墨云层 -->
      <div class="ink-cloud cloud-1"></div>
      <div class="ink-cloud cloud-2"></div>
      <div class="ink-cloud cloud-3"></div>
      
      <!-- 浮动色块 -->
      <div class="bg-blobs">
        <div class="bg-blob blob-1"></div>
        <div class="bg-blob blob-2"></div>
        <div class="bg-blob blob-3"></div>
      </div>
      
      <!-- 网格背景 -->
      <div class="bg-grid"></div>
      
      <!-- 东方纹样 -->
      <div class="pattern-overlay"></div>
    </div>

    <!-- 登录卡片 -->
    <div class="login-card">
      <!-- 中式角装饰 -->
      <div class="chinese-corner top-left"></div>
      <div class="chinese-corner top-right"></div>
      <div class="chinese-corner bottom-left"></div>
      <div class="chinese-corner bottom-right"></div>

      <div class="login-header">
        <div class="header-icon float-animation">
          <svg viewBox="0 0 80 80" width="64" height="64">
            <defs>
              <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#d4a574"/>
                <stop offset="50%" style="stop-color:#f4d06f"/>
                <stop offset="100%" style="stop-color:#d4a574"/>
              </linearGradient>
              <linearGradient id="grad2" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#2563eb"/>
                <stop offset="100%" style="stop-color:#1d4ed8"/>
              </linearGradient>
            </defs>
            <!-- 书卷造型 -->
            <rect x="15" y="45" width="50" height="6" rx="3" fill="#B0C4DE" opacity="0.6"/>
            <path d="M40 10 L15 35 L65 35 Z" fill="url(#grad)" opacity="0.95"/>
            <rect x="20" y="35" width="40" height="18" rx="4" fill="url(#grad2)"/>
            <rect x="26" y="39" width="28" height="4" rx="2" fill="white" opacity="0.6"/>
            <rect x="26" y="45" width="20" height="2.5" rx="1.5" fill="white" opacity="0.4"/>
            <circle cx="40" cy="22" r="5" fill="white" opacity="0.5"/>
            <!-- 中式边框装饰 -->
            <rect x="8" y="8" width="64" height="64" rx="8" fill="none" stroke="url(#grad)" stroke-width="1" opacity="0.3"/>
          </svg>
        </div>
        <h1 class="header-title gold-text">综测服务智能体</h1>
        <p class="header-sub">重庆工程学院 · 综合素质测评系统</p>
        <div class="header-divider">
          <span class="divider-line"></span>
          <span class="divider-dot"></span>
          <span class="divider-line"></span>
        </div>
      </div>

      <el-form
        :model="form"
        :rules="dynamicRules"
        ref="loginFormRef"
        class="login-form"
      >
        <!-- 学号 -->
        <el-form-item prop="studentId">
          <div class="form-row">
            <span class="form-label">
              <span class="label-icon">👤</span>学号
            </span>
            <el-input
              v-model="form.studentId"
              placeholder="学生请输入学号，管理员输入 admin"
              size="large"
              class="form-input"
            />
          </div>
        </el-form-item>

        <!-- QQ号 -->
        <el-form-item prop="qq">
          <div class="form-row">
            <span class="form-label">
              <span class="label-icon">💬</span>QQ号
            </span>
            <el-input
              v-model="form.qq"
              placeholder="请输入QQ号"
              size="large"
              class="form-input"
            />
          </div>
        </el-form-item>

        <!-- 管理员提示 -->
        <el-alert
          v-if="isAdmin"
          title="管理员模式"
          description="已识别为管理员账号，点击进入将跳转至管理端"
          type="info"
          :closable="false"
          show-icon
          class="admin-hint glow-border"
        />

        <!-- 学生管理员提示 -->
        <el-alert
          v-if="isStudentAdmin"
          title="学生管理员模式"
          description="已识别为学生管理员账号，具有学生身份和管理权限"
          type="warning"
          :closable="false"
          show-icon
          class="admin-hint glow-border"
        />

        <!-- 分割线 -->
        <div v-if="!isAdmin" class="divider">
          <span class="divider-text">首次登录信息</span>
        </div>

        <!-- ABCD四类素质分 -->
        <template v-if="!isAdmin">
          <el-form-item label="素质分" prop="scoreA">
            <div class="score-inputs">
              <div class="score-row">
                <div class="score-item hover-scale">
                  <span class="score-label-a">A类 · 思想品德</span>
                  <el-input-number
                    v-model="form.scoreA"
                    :min="0"
                    :max="100"
                    controls-position="right"
                    class="score-number"
                  />
                </div>
                <div class="score-item hover-scale">
                  <span class="score-label-b">B类 · 科学文化</span>
                  <el-input-number
                    v-model="form.scoreB"
                    :min="0"
                    :max="100"
                    controls-position="right"
                    class="score-number"
                  />
                </div>
              </div>
              <div class="score-row">
                <div class="score-item hover-scale">
                  <span class="score-label-c">C类 · 身体心理</span>
                  <el-input-number
                    v-model="form.scoreC"
                    :min="0"
                    :max="100"
                    controls-position="right"
                    class="score-number"
                  />
                </div>
                <div class="score-item hover-scale">
                  <span class="score-label-d">D类 · 劳动实践</span>
                  <el-input-number
                    v-model="form.scoreD"
                    :min="0"
                    :max="100"
                    controls-position="right"
                    class="score-number"
                  />
                </div>
              </div>
              <div class="score-summary">
                <div class="summary-bar">
                  <span class="summary-text">预估加权总分</span>
                  <span class="summary-value count-up">{{ totalScore }}</span>
                </div>
              </div>
            </div>
          </el-form-item>
        </template>

        <!-- 目标分数 -->
        <el-form-item label="目标分数" prop="scoreTarget">
          <div class="form-row">
            <span class="form-label">
              <span class="label-icon">🎯</span>目标
            </span>
            <el-input-number
              v-model="form.scoreTarget"
              :min="1"
              :max="100"
              controls-position="right"
              class="target-score-input"
            />
            <span class="target-hint">/ 100 分</span>
          </div>
        </el-form-item>

        <!-- 年级选择 -->
        <el-form-item v-if="!isAdmin" label="年级" prop="grade">
          <el-radio-group v-model="form.grade" class="grade-group">
            <el-radio-button value="大一">大一</el-radio-button>
            <el-radio-button value="大二">大二</el-radio-button>
            <el-radio-button value="大三">大三</el-radio-button>
            <el-radio-button value="大四">大四</el-radio-button>
          </el-radio-group>
        </el-form-item>

        <!-- 感兴趣的活动类型 -->
        <el-form-item v-if="!isAdmin" label="感兴趣的活动类型" prop="interests" class="interest-item">
          <div class="interest-label-sub">可多选</div>
          <div class="interest-list">
            <el-checkbox
              v-for="item in interestOptions"
              :key="item.value"
              v-model="form.interests"
              :value="item.value"
              class="interest-checkbox"
            >
              <div class="checkbox-content">
                <span class="checkbox-name">{{ item.label }}</span>
                <span class="checkbox-desc">{{ item.desc }}</span>
              </div>
            </el-checkbox>
          </div>
        </el-form-item>

        <!-- 进入按钮 -->
        <el-form-item class="submit-item">
          <el-button
            type="primary"
            size="large"
            class="submit-btn"
            :loading="loading"
            @click="handleLogin"
          >
            <span class="btn-text">{{ isAdmin ? '进入管理端' : '进入系统' }}</span>
            <span class="btn-arrow">→</span>
          </el-button>
        </el-form-item>

        <!-- 底部提示 -->
        <div class="footer-hint">
          <p>首次登录后，ABCD分数可在学生端随时调整</p>
          <p>
            <code>admin</code> 管理员 ·
            <code>stuadmin1</code> 学生管理员
          </p>
        </div>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const loginFormRef = ref(null)
const loading = ref(false)

const form = reactive({
  studentId: '',
  qq: '',
  grade: '',
  scoreA: 50,
  scoreB: 50,
  scoreC: 0,
  scoreD: 0,
  scoreTarget: 100,
  interests: []
})

const isAdmin = computed(() => {
  return form.studentId.toLowerCase() === 'admin'
})

const isStudentAdmin = computed(() => {
  return form.studentId.toLowerCase().includes('stuadmin')
})

const isNormalStudent = computed(() => {
  return !isAdmin.value && !isStudentAdmin.value && form.studentId.length > 0
})

const totalScore = computed(() => {
  return (form.scoreA * 0.35 + form.scoreB * 0.30 + form.scoreC * 0.20 + form.scoreD * 0.15).toFixed(2)
})

const dynamicRules = computed(() => {
  const base = {
    studentId: [
      { required: true, message: '请输入学号', trigger: 'blur' },
      { min: 1, max: 20, message: '学号长度 1-20 位', trigger: 'blur' }
    ],
    qq: [
      { required: true, message: '请输入QQ号', trigger: 'blur' }
    ]
  }
  if (!isAdmin.value) {
    base.grade = [
      { required: true, message: '请选择年级', trigger: 'change' }
    ]
    base.interests = [
      { required: true, message: '请至少选择一个感兴趣的活动类型', trigger: 'change' }
    ]
  }
  return base
})

const interestOptions = [
  { value: 'D类实践', label: 'D类·劳动实践', desc: '志愿服务、社会实践' },
  { value: 'B类竞赛', label: 'B类·科学文化', desc: '学科竞赛、科研项目' },
  { value: 'A类活动', label: 'A类·思想品德', desc: '思政讲座、评优评先' },
  { value: 'C类运动', label: 'C类·身体心理', desc: '体育运动、心理健康' }
]

const handleLogin = async () => {
  if (!loginFormRef.value) return

  await loginFormRef.value.validate(async (valid) => {
    if (valid) {
      loading.value = true
      try {
        const payload = {
          student_id: form.studentId,
          qq: form.qq,
          grade: form.grade || null,
          score_a: form.scoreA,
          score_b: form.scoreB,
          score_c: form.scoreC,
          score_d: form.scoreD,
          score_target: form.scoreTarget,
          interests: form.interests || []
        }

        const res = await fetch('http://localhost:8000/api/entry', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        })

        if (!res.ok) {
          const err = await res.json()
          ElMessage.error(err.detail || '登录失败')
          loading.value = false
          return
        }

        const data = await res.json()
        localStorage.setItem('studentInfo', JSON.stringify({
          studentId: data.student_id,
          name: data.name,
          qq: form.qq,
          grade: form.grade || '',
          interests: form.interests || [],
          scoreA: form.scoreA,
          scoreB: form.scoreB,
          scoreC: form.scoreC,
          scoreD: form.scoreD,
          scoreTarget: form.scoreTarget,
          totalScore: totalScore.value,
          role: data.role,
          isNewUser: data.is_new_user
        }))

        ElMessage.success('登录成功！')
        router.push(data.redirect)
        loading.value = false
      } catch (err) {
        console.error('登录请求失败:', err)
        ElMessage.error('后端服务未启动，请检查连接')
        loading.value = false
      }
    }
  })
}
</script>

<style scoped>
/* ===== 背景层 ===== */
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  position: relative;
  overflow: hidden;
  background: linear-gradient(135deg, #0f1419 0%, #1a1f35 30%, #16213e 60%, #1a1f35 100%);
}

.bg-decoration {
  position: absolute;
  inset: 0;
  z-index: 0;
}

/* 水墨云层效果 */
.ink-cloud {
  position: absolute;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.06) 0%, transparent 70%);
  filter: blur(60px);
  animation: cloudFloat 30s ease-in-out infinite;
}

.cloud-1 {
  width: 600px; height: 200px;
  top: 10%; left: -10%;
  animation-duration: 35s;
}

.cloud-2 {
  width: 400px; height: 150px;
  top: 60%; right: -5%;
  animation-duration: 40s;
  animation-delay: -10s;
}

.cloud-3 {
  width: 300px; height: 100px;
  top: 30%; right: 20%;
  animation-duration: 25s;
  animation-delay: -5s;
}

@keyframes cloudFloat {
  0%, 100% { transform: translate(0, 0); }
  25% { transform: translate(80px, -30px); }
  50% { transform: translate(-40px, 20px); }
  75% { transform: translate(60px, 10px); }
}

/* 浮动色块 */
.bg-blobs {
  position: absolute;
  inset: 0;
  filter: blur(80px);
  opacity: 0.5;
}

.bg-blob {
  position: absolute;
  border-radius: 50%;
  animation: blobFloat 20s ease-in-out infinite alternate;
}

.blob-1 {
  width: 500px; height: 500px;
  background: radial-gradient(circle, #4A90D9 0%, transparent 70%);
  top: -200px; left: -100px;
  animation-duration: 18s;
}

.blob-2 {
  width: 400px; height: 400px;
  background: radial-gradient(circle, #27AE60 0%, transparent 70%);
  bottom: -150px; right: -100px;
  animation-duration: 22s;
  animation-delay: -5s;
}

.blob-3 {
  width: 350px; height: 350px;
  background: radial-gradient(circle, #d4a574 0%, transparent 70%);
  top: 40%; left: 50%;
  animation-duration: 25s;
  animation-delay: -10s;
}

@keyframes blobFloat {
  0% { transform: translate(0, 0) scale(1); }
  33% { transform: translate(80px, -60px) scale(1.1); }
  66% { transform: translate(-40px, 40px) scale(0.9); }
  100% { transform: translate(20px, -20px) scale(1.05); }
}

/* 网格背景 */
.bg-grid {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(255, 255, 255, 0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.03) 1px, transparent 1px);
  background-size: 60px 60px;
}

/* 东方纹样覆盖层 */
.pattern-overlay {
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M30 5l2 8H28l2-8zm0 10l-3 6 3 6-3-6 3-6zm0 20l2 8H28l2-8zm0 10l-3 6 3 6-3-6 3-6z' fill='%23d4a574' fill-opacity='0.03' fill-rule='evenodd'/%3E%3C/svg%3E");
}

/* ===== 卡片 ===== */
.login-card {
  background: rgba(255, 255, 255, 0.97);
  border-radius: 24px;
  padding: 52px 48px;
  width: 100%;
  max-width: 540px;
  position: relative;
  z-index: 1;
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.5);
  box-shadow:
    0 4px 6px rgba(0, 0, 0, 0.07),
    0 15px 40px rgba(0, 0, 0, 0.15),
    0 40px 100px rgba(0, 0, 0, 0.25);
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.login-card:hover {
  box-shadow:
    0 4px 6px rgba(0, 0, 0, 0.07),
    0 20px 50px rgba(0, 0, 0, 0.18),
    0 50px 120px rgba(0, 0, 0, 0.3);
  transform: translateY(-6px) scale(1.02);
  border-color: rgba(212, 165, 116, 0.8);
}

/* 中式角装饰 */
.chinese-corner {
  position: absolute;
  width: 35px;
  height: 35px;
  border: 2px solid #d4a574;
  opacity: 0.7;
}

.chinese-corner.top-left {
  top: 15px;
  left: 15px;
  border-right: none;
  border-bottom: none;
}

.chinese-corner.top-right {
  top: 15px;
  right: 15px;
  border-left: none;
  border-bottom: none;
}

.chinese-corner.bottom-left {
  bottom: 15px;
  left: 15px;
  border-right: none;
  border-top: none;
}

.chinese-corner.bottom-right {
  bottom: 15px;
  right: 15px;
  border-left: none;
  border-top: none;
}

/* ===== 头部 ===== */
.login-header {
  text-align: center;
  margin-bottom: 40px;
}

.header-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 90px;
  height: 90px;
  background: linear-gradient(135deg, #f8f4e8 0%, #e8dfd0 100%);
  border-radius: 24px;
  margin-bottom: 20px;
  box-shadow: 0 8px 24px rgba(212, 165, 116, 0.2);
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
  cursor: pointer;
}

.header-icon:hover {
  transform: scale(1.15) rotate(-5deg);
  box-shadow: 0 16px 40px rgba(212, 165, 116, 0.4), 0 0 0 6px rgba(212, 165, 116, 0.1);
}

.header-title {
  font-size: 30px;
  font-weight: 700;
  letter-spacing: 3px;
  margin-bottom: 10px;
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
  display: inline-block;
}

.header-title:hover {
  transform: scale(1.03);
  letter-spacing: 4px;
}

.header-sub {
  font-size: 14px;
  color: #8b9aab;
  letter-spacing: 1.5px;
  transition: color 0.35s ease;
}

.header-sub:hover {
  color: #d4a574;
}

.header-divider {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  margin-top: 16px;
}

.divider-line {
  width: 60px;
  height: 1px;
  background: linear-gradient(to right, transparent, #d4a574, transparent);
}

.divider-dot {
  width: 8px;
  height: 8px;
  background: #d4a574;
  border-radius: 50%;
}

/* ===== 表单 ===== */
.login-form {
  width: 100%;
}

.login-form :deep(.el-form-item) {
  margin-bottom: 22px;
}

.login-form :deep(.el-form-item__label) {
  font-size: 15px;
  font-weight: 600;
  color: #2c3e50;
  padding-bottom: 8px;
}

.admin-hint {
  border-radius: 14px;
  margin-bottom: 22px;
  border: none;
}

.form-row {
  display: flex;
  align-items: center;
  gap: 16px;
  width: 100%;
}

.form-label {
  display: flex;
  align-items: center;
  gap: 8px;
  width: 75px;
  text-align: right;
  font-size: 15px;
  font-weight: 600;
  color: #5a6d7e;
  flex-shrink: 0;
}

.label-icon {
  font-size: 18px;
}

.form-input {
  flex: 1;
}

.form-input :deep(.el-input__wrapper) {
  border-radius: 12px;
  padding: 8px 16px;
  box-shadow: none;
  border: 2px solid #e2e8f0;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  background: #fafbfc;
}

.form-input :deep(.el-input__wrapper:hover) {
  border-color: #94a3b8;
  background: #ffffff;
  transform: scale(1.02);
  box-shadow: 0 4px 14px rgba(37, 99, 235, 0.1);
}

.form-input :deep(.el-input__wrapper.is-focus) {
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.15), 0 6px 18px rgba(37, 99, 235, 0.12);
  background: #ffffff;
  transform: scale(1.02);
}

/* 分割线 */
.divider {
  display: flex;
  align-items: center;
  margin: 32px 0;
}

.divider::before,
.divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background: linear-gradient(to right, transparent, #d4a574, transparent);
}

.divider-text {
  padding: 0 20px;
  font-size: 14px;
  color: #8b9aab;
  font-weight: 600;
  letter-spacing: 2px;
}

/* ===== ABCD素质分 ===== */
.score-inputs {
  width: 100%;
}

.score-row {
  display: flex;
  gap: 16px;
  margin-bottom: 14px;
}

.score-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  padding: 20px 14px 16px;
  background: #fafbfc;
  border-radius: 14px;
  border: 2px solid #e2e8f0;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.score-item:hover {
  border-color: #d4a574;
  background: #fdfcf9;
  transform: translateY(-4px) scale(1.02);
  box-shadow: 0 12px 28px rgba(212, 165, 116, 0.2);
}

.score-label-a, .score-label-b, .score-label-c, .score-label-d {
  font-size: 13px;
  font-weight: 600;
  white-space: nowrap;
  padding: 4px 12px;
  border-radius: 8px;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.score-label-a { color: #b8860b; background: #fef9c3; }
.score-label-b { color: #059669; background: #d1fae5; }
.score-label-c { color: #2563eb; background: #dbeafe; }
.score-label-d { color: #d97706; background: #fef3c7; }

.score-item:hover .score-label-a,
.score-item:hover .score-label-b,
.score-item:hover .score-label-c,
.score-item:hover .score-label-d {
  transform: scale(1.08);
}

.score-number {
  width: 100%;
}

.score-number :deep(.el-input__wrapper) {
  border-radius: 10px;
  box-shadow: none;
  border: 2px solid #e2e8f0;
  background: #ffffff;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.score-number :deep(.el-input__wrapper:hover) {
  transform: scale(1.03);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.score-number :deep(.el-input__wrapper.is-focus) {
  border-color: #2563eb;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12), 0 4px 12px rgba(37, 99, 235, 0.1);
  transform: scale(1.03);
}

.score-summary {
  margin-top: 16px;
  background: linear-gradient(135deg, #fef9c3 0%, #fef3c7 100%);
  border-radius: 14px;
  padding: 18px 20px;
  border: 1px solid #fde68a;
}

.summary-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.summary-text {
  font-size: 14px;
  color: #b8860b;
  font-weight: 600;
}

.summary-value {
  font-size: 32px;
  font-weight: 800;
  color: #1a1a2e;
  font-variant-numeric: tabular-nums;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  display: inline-block;
}

.score-summary:hover .summary-value {
  transform: scale(1.1);
  color: #d4a574;
}

/* 目标分数 */
.target-score-input {
  width: 140px;
}

.target-score-input :deep(.el-input__wrapper) {
  border-radius: 10px;
  box-shadow: none;
  border: 2px solid #e2e8f0;
  background: #fafbfc;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.target-score-input :deep(.el-input__wrapper:hover) {
  transform: scale(1.03);
  box-shadow: 0 2px 8px rgba(37, 99, 235, 0.08);
}

.target-score-input :deep(.el-input__wrapper.is-focus) {
  border-color: #2563eb;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12), 0 4px 12px rgba(37, 99, 235, 0.1);
  transform: scale(1.03);
}

.target-hint {
  font-size: 16px;
  font-weight: 600;
  color: #64748b;
  transition: color 0.35s ease;
}

.target-hint:hover {
  color: #2563eb;
}

/* 年级选择 */
.grade-group {
  width: 100%;
  display: flex;
}

.grade-group :deep(.el-radio-button__inner) {
  padding: 14px 28px;
  font-size: 14px;
  border-color: #e2e8f0;
  background: #f8fafc;
  color: #64748b;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  font-weight: 500;
  border-radius: 0;
}

.grade-group :deep(.el-radio-button__inner:hover) {
  transform: scale(1.06);
  color: #d4a574;
  border-color: #d4a574;
  box-shadow: 0 4px 12px rgba(212, 165, 116, 0.2);
  z-index: 2;
  position: relative;
}

.grade-group :deep(.el-radio-button:first-child .el-radio-button__inner) {
  border-radius: 12px 0 0 12px;
}

.grade-group :deep(.el-radio-button:last-child .el-radio-button__inner) {
  border-radius: 0 12px 12px 0;
}

.grade-group :deep(.el-radio-button.is-checked .el-radio-button__inner) {
  background: linear-gradient(135deg, #d4a574 0%, #b8946a 100%);
  border-color: #b8946a;
  color: #ffffff;
  box-shadow: 0 6px 18px rgba(212, 165, 116, 0.4);
  transform: scale(1.08);
  z-index: 3;
  position: relative;
}

/* 兴趣选择 */
.interest-item {
  margin-bottom: 30px;
}

.interest-item :deep(.el-form-item__content) {
  flex-direction: column;
  align-items: flex-start;
}

.interest-label-sub {
  font-size: 13px;
  color: #94a3b8;
  margin-bottom: 12px;
}

.interest-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  width: 100%;
}

.interest-checkbox {
  width: 100%;
  margin: 0 !important;
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
  transform-origin: left center;
  position: relative;
  z-index: 1;
}

.interest-checkbox:hover {
  z-index: 5;
}

.interest-checkbox :deep(.el-checkbox__label) {
  width: 100%;
  padding: 14px 18px;
  border-radius: 12px;
  border: 2px solid #e2e8f0;
  background: #f8fafc;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  position: relative;
  overflow: hidden;
}

.interest-checkbox :deep(.el-checkbox__label::before) {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(212, 165, 116, 0.15), transparent);
  opacity: 0;
  transition: opacity 0.35s ease;
  pointer-events: none;
}

.interest-checkbox:hover :deep(.el-checkbox__label) {
  border-color: #d4a574;
  background: #fdfcf9;
  transform: scale(1.04) translateX(6px);
  box-shadow: 0 10px 30px rgba(212, 165, 116, 0.25), 0 4px 12px rgba(0, 0, 0, 0.08);
}

.interest-checkbox:hover :deep(.el-checkbox__label::before) {
  opacity: 1;
}

.interest-checkbox :deep(.el-checkbox.is-checked .el-checkbox__label) {
  background: linear-gradient(135deg, #eff6ff 0%, #dbeafe 100%);
  border-color: #2563eb;
  transform: scale(1.04) translateX(6px);
  box-shadow: 0 8px 25px rgba(37, 99, 235, 0.3), 0 3px 10px rgba(0, 0, 0, 0.06);
}

.interest-checkbox :deep(.el-checkbox.is-checked .el-checkbox__label::before) {
  background: linear-gradient(135deg, rgba(37, 99, 235, 0.15), transparent);
  opacity: 1;
}

.interest-checkbox :deep(.el-checkbox__input.is-checked .el-checkbox__inner) {
  background: #2563eb;
  border-color: #2563eb;
  transform: scale(1.05);
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.interest-checkbox :deep(.el-checkbox__input .el-checkbox__inner) {
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.interest-checkbox:hover :deep(.el-checkbox__input .el-checkbox__inner) {
  transform: scale(1.15);
  border-color: #2563eb;
}

.checkbox-content {
  display: flex;
  flex-direction: column;
  gap: 4px;
  position: relative;
  z-index: 1;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.interest-checkbox:hover .checkbox-name {
  color: #d4a574;
}

.interest-checkbox:hover .checkbox-desc {
  color: #475569;
}

.checkbox-name {
  font-size: 15px;
  font-weight: 600;
  color: #1e293b;
  transition: color 0.35s ease;
}

.checkbox-desc {
  font-size: 13px;
  color: #94a3b8;
  transition: color 0.35s ease;
}

/* 提交按钮 */
.submit-item {
  margin-top: 36px;
  margin-bottom: 0 !important;
}

.submit-item :deep(.el-form-item__content) {
  justify-content: center;
}

.submit-btn {
  width: 240px;
  height: 54px;
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 8px;
  border-radius: 16px;
  background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 50%, #1e3a5f 100%);
  border: none;
  color: #fff;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
  box-shadow: 0 6px 20px rgba(30, 58, 95, 0.4);
  overflow: hidden;
  position: relative;
}

.submit-btn::before {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, transparent, rgba(255, 255, 255, 0.15), transparent);
  transform: translateX(-100%);
  transition: transform 0.5s ease;
}

.submit-btn:hover::before {
  transform: translateX(100%);
}

.submit-btn:hover {
  transform: translateY(-4px) scale(1.06);
  box-shadow: 0 16px 40px rgba(30, 58, 95, 0.5), 0 4px 12px rgba(212, 165, 116, 0.2);
}

.submit-btn:active {
  transform: translateY(-2px) scale(1.03);
}

.btn-text {
  display: inline-block;
  margin-right: 8px;
}

.btn-arrow {
  display: inline-block;
  transition: transform 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.submit-btn:hover .btn-arrow {
  transform: translateX(8px) scale(1.3);
}

/* 底部提示 */
.footer-hint {
  text-align: center;
  margin-top: 28px;
  padding-top: 20px;
  border-top: 1px solid #f1f5f9;
}

.footer-hint p {
  font-size: 13px;
  color: #94a3b8;
  margin-bottom: 6px;
}

.footer-hint code {
  background: #f1f5f9;
  padding: 4px 12px;
  border-radius: 8px;
  color: #1e3a5f;
  font-weight: 600;
  font-size: 13px;
  border: 1px solid #e2e8f0;
}

/* 响应式 */
@media (max-width: 580px) {
  .login-card {
    padding: 36px 24px;
  }
  .header-icon {
    width: 70px;
    height: 70px;
  }
  .header-title {
    font-size: 24px;
  }
  .form-row {
    flex-direction: column;
    align-items: stretch;
    gap: 10px;
  }
  .form-label {
    width: auto;
    text-align: left;
  }
  .score-row {
    flex-direction: column;
    gap: 12px;
  }
  .grade-group :deep(.el-radio-button__inner) {
    padding: 12px 16px;
    font-size: 13px;
  }
  .submit-btn {
    width: 100%;
    letter-spacing: 6px;
  }
}
</style>