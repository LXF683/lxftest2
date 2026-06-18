<template>
  <div class="admin-container">
    <!-- 装饰背景层 -->
    <div class="bg-decoration">
      <div class="ink-cloud cloud-1"></div>
      <div class="ink-cloud cloud-2"></div>
      <div class="bg-grid"></div>
      <div class="pattern-overlay"></div>
    </div>

    <!-- 顶部导航栏 -->
    <header class="admin-nav">
      <div class="nav-left">
        <span class="nav-icon float-animation">
          <svg viewBox="0 0 64 64" width="42" height="42">
            <defs>
              <linearGradient id="adminGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#d4a574"/>
                <stop offset="50%" style="stop-color:#f4d06f"/>
                <stop offset="100%" style="stop-color:#d4a574"/>
              </linearGradient>
            </defs>
            <rect x="8" y="8" width="48" height="48" rx="12" fill="url(#adminGrad)" opacity="0.9"/>
            <rect x="14" y="14" width="36" height="36" rx="8" fill="#1e3a5f"/>
            <rect x="20" y="20" width="8" height="24" rx="4" fill="#d4a574"/>
            <rect x="30" y="20" width="8" height="18" rx="4" fill="#d4a574" opacity="0.7"/>
            <rect x="40" y="20" width="4" height="12" rx="2" fill="#d4a574" opacity="0.5"/>
          </svg>
        </span>
        <div class="nav-title-group">
          <h1 class="nav-title gold-text">综测服务智能体</h1>
          <span class="nav-subtitle">管理端</span>
        </div>
      </div>
      <div class="nav-right">
        <el-tag type="info" effect="plain" class="admin-tag pulse-glow">管理员</el-tag>
        <el-button text class="logout-btn" @click="handleLogout">
          <el-icon><SwitchButton /></el-icon>
          退出登录
        </el-button>
      </div>
    </header>

    <!-- 统计卡片 -->
    <section class="stats-section">
      <el-row :gutter="20">
        <el-col :xs="24" :sm="12" :lg="6">
          <div class="stat-card card-hover">
            <div class="chinese-corner top-left"></div>
            <div class="chinese-corner top-right"></div>
            <div class="chinese-corner bottom-left"></div>
            <div class="chinese-corner bottom-right"></div>
            <div class="stat-icon icon-pending">
              <el-icon :size="24"><Clock /></el-icon>
            </div>
            <div class="stat-content">
              <div class="stat-value count-up">{{ pendingCount }}</div>
              <div class="stat-label">待审核</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :lg="6">
          <div class="stat-card card-hover">
            <div class="chinese-corner top-left"></div>
            <div class="chinese-corner top-right"></div>
            <div class="chinese-corner bottom-left"></div>
            <div class="chinese-corner bottom-right"></div>
            <div class="stat-icon icon-approved">
              <el-icon :size="24"><CircleCheck /></el-icon>
            </div>
            <div class="stat-content">
              <div class="stat-value count-up">{{ approvedCount }}</div>
              <div class="stat-label">已通过</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :lg="6">
          <div class="stat-card card-hover">
            <div class="chinese-corner top-left"></div>
            <div class="chinese-corner top-right"></div>
            <div class="chinese-corner bottom-left"></div>
            <div class="chinese-corner bottom-right"></div>
            <div class="stat-icon icon-rejected">
              <el-icon :size="24"><CircleClose /></el-icon>
            </div>
            <div class="stat-content">
              <div class="stat-value count-up">{{ rejectedCount }}</div>
              <div class="stat-label">已驳回</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="24" :sm="12" :lg="6">
          <div class="stat-card card-hover">
            <div class="chinese-corner top-left"></div>
            <div class="chinese-corner top-right"></div>
            <div class="chinese-corner bottom-left"></div>
            <div class="chinese-corner bottom-right"></div>
            <div class="stat-icon icon-total">
              <el-icon :size="24"><Histogram /></el-icon>
            </div>
            <div class="stat-content">
              <div class="stat-value count-up">{{ totalActivities }}</div>
              <div class="stat-label">总活动</div>
            </div>
          </div>
        </el-col>
      </el-row>
    </section>

    <!-- Tabs 区域 -->
    <section class="tabs-section">
      <el-tabs v-model="activeTab" class="admin-tabs" @tab-change="onTabChange">
        <!-- ===== 待审核 Tab ===== -->
        <el-tab-pane label="待审核活动" name="pending">
          <div class="tab-header">
            <span class="tab-title">待审核列表</span>
            <span class="tab-count">{{ pendingActivities.length }} 条待处理</span>
          </div>
          <el-table :data="pendingActivities" stripe class="admin-table" v-loading="loading">
            <el-table-column prop="id" label="ID" width="70" />
            <el-table-column prop="title" label="活动名称" min-width="160" show-overflow-tooltip>
              <template #default="{ row }">
                <span class="activity-title">{{ row.title }}</span>
              </template>
            </el-table-column>
            <el-table-column prop="category" label="类别" width="90">
              <template #default="{ row }">
                <el-tag :type="getCategoryType(row.category)" size="small" class="category-tag">
                  {{ row.category }}类
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="scoreValue" label="分值" width="80" align="center">
              <template #default="{ row }">
                <span class="score-badge">+{{ row.scoreValue }}</span>
              </template>
            </el-table-column>
            <el-table-column prop="organizer" label="发起单位" width="120" show-overflow-tooltip />
            <el-table-column prop="targetGrade" label="面向年级" width="110" show-overflow-tooltip />
            <el-table-column prop="capacity" label="人数" width="70" align="center" />
            <el-table-column prop="location" label="活动地点" width="120" show-overflow-tooltip />
            <el-table-column prop="description" label="活动介绍" min-width="140" show-overflow-tooltip />
            <el-table-column prop="notes" label="注意事项" min-width="120" show-overflow-tooltip />
            <el-table-column prop="submitter" label="发布人" width="100" />
            <el-table-column prop="submitTime" label="提交时间" width="150" />
            <el-table-column label="操作" width="160" fixed="right">
              <template #default="{ row }">
                <el-popconfirm title="确定通过该活动吗？" @confirm="handleApprove(row)">
                  <template #reference>
                    <el-button type="success" link size="small" class="action-btn approve-btn">
                      <el-icon class="btn-icon"><Check /></el-icon>
                      通过
                    </el-button>
                  </template>
                </el-popconfirm>
                <el-button type="danger" link size="small" class="action-btn reject-btn" @click="openRejectDialog(row)">
                  <el-icon class="btn-icon"><Close /></el-icon>
                  驳回
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>

        <!-- ===== 全部活动 Tab ===== -->
        <el-tab-pane label="全部活动" name="all">
          <!-- 筛选栏 -->
          <div class="filter-bar">
            <el-input
              v-model="searchForm.keyword"
              placeholder="搜索活动名称..."
              clearable
              class="search-input"
              @clear="handleSearch"
              @keyup.enter="handleSearch"
            >
              <template #prefix>
                <el-icon class="search-icon"><Search /></el-icon>
              </template>
            </el-input>

            <el-select v-model="searchForm.category" placeholder="活动类别" clearable @change="handleSearch">
              <el-option label="A类·思想品德" value="A" />
              <el-option label="B类·科学文化" value="B" />
              <el-option label="C类·身体心理" value="C" />
              <el-option label="D类·劳动实践" value="D" />
            </el-select>

            <el-select v-model="searchForm.status" placeholder="活动状态" clearable @change="handleSearch">
              <el-option label="待审核" value="待审核" />
              <el-option label="已通过" value="已通过" />
              <el-option label="已驳回" value="已驳回" />
              <el-option label="报名中" value="报名中" />
              <el-option label="进行中" value="进行中" />
              <el-option label="已结束" value="已结束" />
            </el-select>

            <el-button type="primary" class="search-btn" @click="handleSearch">
              <el-icon><Search /></el-icon>
              查询
            </el-button>
            <el-button class="reset-btn" @click="handleReset">
              <el-icon><Refresh /></el-icon>
              重置
            </el-button>
          </div>

          <!-- 操作按钮 -->
          <div class="action-buttons">
            <el-button type="primary" class="add-btn" @click="openAddDialog">
              <el-icon><Plus /></el-icon>
              新增活动
            </el-button>
            <el-button type="danger" :disabled="selectedIds.length === 0" class="delete-btn" @click="handleBatchDelete">
              <el-icon><Delete /></el-icon>
              批量删除 ({{ selectedIds.length }})
            </el-button>
            <span class="selected-info">已选 {{ selectedIds.length }} 项 | 共 {{ totalActivities }} 条</span>
          </div>

          <!-- 数据表格 -->
          <el-table
            :data="allActivities"
            stripe
            @selection-change="handleSelectionChange"
            class="admin-table"
            v-loading="loading"
          >
            <el-table-column type="selection" width="55" />
            <el-table-column prop="id" label="ID" width="80" />
            <el-table-column prop="title" label="活动名称" min-width="180" show-overflow-tooltip>
              <template #default="{ row }">
                <span class="activity-title">{{ row.title }}</span>
              </template>
            </el-table-column>
            <el-table-column prop="category" label="类别" width="100">
              <template #default="{ row }">
                <el-tag :type="getCategoryType(row.category)" size="small" class="category-tag">
                  {{ row.category }}类
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="scoreValue" label="分值" width="80" align="center">
              <template #default="{ row }">
                <span class="score-badge">+{{ row.scoreValue }}</span>
              </template>
            </el-table-column>
            <el-table-column prop="creditHours" label="学时" width="80" align="center" />
            <el-table-column prop="organizer" label="发起单位" width="140" show-overflow-tooltip />
            <el-table-column prop="current_status" label="状态" width="100">
              <template #default="{ row }">
                <el-tag :type="getFullStatusType(row.current_status)" size="small" class="status-tag">
                  {{ row.current_status }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="apply_end" label="申请截止" width="140" />
            <el-table-column label="操作" width="160" fixed="right">
              <template #default="{ row }">
                <el-button type="primary" link size="small" class="action-btn edit-btn" @click="openEditDialog(row)">
                  <el-icon class="btn-icon"><EditPen /></el-icon>
                  编辑
                </el-button>
                <el-button type="danger" link size="small" class="action-btn delete-btn" @click="handleDelete(row)">
                  <el-icon class="btn-icon"><DeleteFilled /></el-icon>
                  删除
                </el-button>
              </template>
            </el-table-column>
          </el-table>

          <!-- 分页 -->
          <div class="pagination-wrapper">
            <el-pagination
              v-model:current-page="currentPage"
              v-model:page-size="pageSize"
              :page-sizes="[10, 20, 50]"
              :total="totalActivities"
              layout="total, sizes, prev, pager, next"
              background
              @current-change="loadActivities"
              @size-change="loadActivities"
            />
          </div>
        </el-tab-pane>
      </el-tabs>
    </section>

    <!-- 新增/编辑对话框 -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '编辑活动' : '新增活动'"
      width="700px"
      :close-on-click-modal="false"
      class="activity-dialog"
    >
      <div class="dialog-decoration">
        <div class="chinese-corner top-left"></div>
        <div class="chinese-corner top-right"></div>
        <div class="chinese-corner bottom-left"></div>
        <div class="chinese-corner bottom-right"></div>
      </div>
      <el-form
        ref="formRef"
        :model="activityForm"
        :rules="activityRules"
        label-width="100px"
        class="activity-form"
      >
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="活动名称" prop="title">
              <el-input v-model="activityForm.title" placeholder="请输入活动名称" class="form-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="活动类别" prop="category">
              <el-select v-model="activityForm.category" placeholder="请选择类别" style="width: 100%" class="form-select">
                <el-option label="A类·思想品德" value="A" />
                <el-option label="B类·科学文化" value="B" />
                <el-option label="C类·身体心理" value="C" />
                <el-option label="D类·劳动实践" value="D" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="发起单位" prop="organizer">
              <el-input v-model="activityForm.organizer" placeholder="请输入发起单位" class="form-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="分值" prop="scoreValue">
              <el-input-number v-model="activityForm.scoreValue" :min="1" :max="20" style="width: 100%" class="form-input" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="面向年级" prop="targetGrade">
              <el-select v-model="activityForm.targetGrade" placeholder="请选择（可多选）" multiple style="width: 100%" class="form-select">
                <el-option label="大一" value="大一" />
                <el-option label="大二" value="大二" />
                <el-option label="大三" value="大三" />
                <el-option label="大四" value="大四" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="学分" prop="creditHours">
              <el-input-number v-model="activityForm.creditHours" :min="0" :max="10" style="width: 100%" class="form-input" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="报名开始" prop="applyStart">
              <el-date-picker
                v-model="activityForm.applyStart"
                type="datetime"
                placeholder="选择报名开始时间"
                style="width: 100%"
                value-format="YYYY-MM-DDTHH:mm:ss"
                class="form-input"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="报名截止" prop="applyEnd">
              <el-date-picker
                v-model="activityForm.applyEnd"
                type="datetime"
                placeholder="选择报名截止时间"
                style="width: 100%"
                value-format="YYYY-MM-DDTHH:mm:ss"
                class="form-input"
              />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="活动开始" prop="eventStart">
              <el-date-picker
                v-model="activityForm.eventStart"
                type="datetime"
                placeholder="选择活动开始时间"
                style="width: 100%"
                value-format="YYYY-MM-DDTHH:mm:ss"
                class="form-input"
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="活动结束" prop="eventEnd">
              <el-date-picker
                v-model="activityForm.eventEnd"
                type="datetime"
                placeholder="选择活动结束时间"
                style="width: 100%"
                value-format="YYYY-MM-DDTHH:mm:ss"
                class="form-input"
              />
            </el-form-item>
          </el-col>
        </el-row>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="活动人数" prop="capacity">
              <el-input-number v-model="activityForm.capacity" :min="1" style="width: 100%" class="form-input" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="活动地点" prop="location">
              <el-input v-model="activityForm.location" placeholder="请输入活动地点" class="form-input" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="活动介绍" prop="description">
          <el-input
            v-model="activityForm.description"
            type="textarea"
            :rows="3"
            placeholder="请输入活动介绍"
            class="form-textarea"
          />
        </el-form-item>

        <el-form-item label="注意事项" prop="notes">
          <el-input
            v-model="activityForm.notes"
            type="textarea"
            :rows="2"
            placeholder="请输入注意事项"
            class="form-textarea"
          />
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button class="dialog-btn cancel-btn" @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" class="dialog-btn submit-btn" @click="handleSubmit" :loading="submitting">
          {{ isEdit ? '保存修改' : '确认新增' }}
        </el-button>
      </template>
    </el-dialog>

    <!-- 驳回原因对话框 -->
    <el-dialog v-model="rejectDialogVisible" title="驳回原因" width="480px" class="reject-dialog">
      <div class="dialog-decoration-small">
        <div class="chinese-corner top-left"></div>
        <div class="chinese-corner top-right"></div>
      </div>
      <el-input
        v-model="rejectReason"
        type="textarea"
        :rows="3"
        placeholder="请输入驳回原因"
        class="reject-textarea"
      />
      <template #footer>
        <el-button class="dialog-btn cancel-btn" @click="rejectDialogVisible = false">取消</el-button>
        <el-button type="danger" class="dialog-btn reject-btn" @click="handleReject">确认驳回</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Search,
  Plus,
  Delete,
  SwitchButton,
  Clock,
  CircleCheck,
  CircleClose,
  Histogram,
  Check,
  Close,
  EditPen,
  DeleteFilled,
  Refresh
} from '@element-plus/icons-vue'

const router = useRouter()

const API_BASE = 'http://localhost:8000/api'
const currentUser = JSON.parse(localStorage.getItem('studentInfo') || '{}')

const activeTab = ref('pending')

const searchForm = reactive({
  keyword: '',
  category: '',
  status: ''
})

const pendingActivities = ref([])
const allActivities = ref([])
const totalActivities = ref(0)

const pendingCount = computed(() => pendingActivities.value.length)
const approvedCount = ref(0)
const rejectedCount = ref(0)

const currentPage = ref(1)
const pageSize = ref(20)

const loading = ref(false)
const submitting = ref(false)

const selectedIds = ref([])

const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref(null)

const rejectDialogVisible = ref(false)
const rejectReason = ref('')
const rejectTarget = ref(null)

const activityForm = reactive({
  id: null,
  title: '',
  category: '',
  organizer: '',
  targetGrade: [],
  applyStart: '',
  applyEnd: '',
  eventStart: '',
  eventEnd: '',
  creditHours: 2,
  scoreValue: 5,
  location: '',
  description: '',
  notes: '',
  capacity: 50
})

const activityRules = {
  title: [{ required: true, message: '请输入活动名称', trigger: 'blur' }],
  category: [{ required: true, message: '请选择活动类别', trigger: 'change' }],
  organizer: [{ required: true, message: '请输入发起单位', trigger: 'blur' }],
  scoreValue: [{ required: true, message: '请输入分值', trigger: 'blur' }]
}

const loadPending = async () => {
  try {
    loading.value = true
    const res = await fetch(`${API_BASE}/admin/activities/pending`)
    if (res.ok) {
      const data = await res.json()
      pendingActivities.value = data.map(item => ({
        id: item.id,
        title: item.title,
        category: item.category,
        scoreValue: item.score_value,
        organizer: item.organizer || '',
        targetGrade: item.target_grade || '',
        capacity: item.capacity || '',
        location: item.location || '',
        description: item.description || '',
        notes: item.notes || '',
        submitter: item.submitted_by || '',
        submitTime: item.created_at ? new Date(item.created_at).toLocaleString('zh-CN', { hour12: false }).replace(/\//g, '-') : ''
      }))
    }
    loading.value = false
  } catch (err) {
    loading.value = false
    console.error('加载待审核活动失败:', err)
  }
}

const loadActivities = async () => {
  try {
    loading.value = true
    const params = new URLSearchParams({
      page: currentPage.value,
      page_size: pageSize.value
    })
    if (searchForm.keyword) params.append('keyword', searchForm.keyword)
    if (searchForm.category) params.append('category', searchForm.category)
    if (searchForm.status) params.append('status_filter', searchForm.status)

    const res = await fetch(`${API_BASE}/admin/activities?${params}`)
    if (res.ok) {
      const data = await res.json()
      allActivities.value = data.items.map(item => ({
        id: item.id,
        title: item.title,
        category: item.category,
        organizer: item.organizer || '',
        scoreValue: item.score_value,
        creditHours: item.credit_hours || 0,
        target_grade: item.target_grade || '',
        current_status: item.current_status,
        apply_end: item.apply_end ? new Date(item.apply_end).toLocaleString('zh-CN') : '',
        apply_start: item.apply_start,
        event_start: item.event_start,
        event_end: item.event_end,
        location: item.location || '',
        description: item.description || '',
        notes: item.notes || '',
        capacity: item.capacity || '',
        created_at: item.created_at
      }))
      totalActivities.value = data.total

      approvedCount.value = allActivities.value.filter(a => a.current_status === '已通过').length
      rejectedCount.value = allActivities.value.filter(a => a.current_status === '已驳回').length
    }
    loading.value = false
  } catch (err) {
    loading.value = false
    console.error('加载活动列表失败:', err)
  }
}

const onTabChange = (tab) => {
  if (tab === 'pending') loadPending()
  else loadActivities()
}

const getCategoryType = (category) => {
  const map = { A: 'warning', B: 'success', C: 'primary', D: 'danger' }
  return map[category] || 'info'
}

const getFullStatusType = (status) => {
  const map = {
    '待审核': 'info',
    '已通过': 'success',
    '已驳回': 'danger',
    '报名中': 'success',
    '进行中': 'warning',
    '已结束': 'info',
    '未开始': 'warning'
  }
  return map[status] || 'info'
}

const handleSearch = () => {
  currentPage.value = 1
  loadActivities()
}

const handleReset = () => {
  searchForm.keyword = ''
  searchForm.category = ''
  searchForm.status = ''
  currentPage.value = 1
  loadActivities()
}

const handleSelectionChange = (rows) => {
  selectedIds.value = rows.map(r => r.id)
}

const handleApprove = async (row) => {
  try {
    const res = await fetch(`${API_BASE}/admin/activities/${row.id}/approve`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ reviewed_by: 'admin' })
    })
    if (res.ok) {
      ElMessage.success(`活动「${row.title}」已通过审核`)
      loadPending()
      loadActivities()
    } else {
      const errData = await res.json().catch(() => ({}))
      console.error('审批失败:', errData)
      ElMessage.error(errData.detail || '审批失败')
    }
  } catch (err) {
    console.error('审批失败:', err)
    ElMessage.error('审批失败')
  }
}

const openRejectDialog = (row) => {
  rejectTarget.value = row
  rejectReason.value = ''
  rejectDialogVisible.value = true
}

const handleReject = async () => {
  if (!rejectReason.value.trim()) {
    ElMessage.warning('请输入驳回原因')
    return
  }
  try {
    const res = await fetch(`${API_BASE}/admin/activities/${rejectTarget.value.id}/reject`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ reviewed_by: 'admin', comment: rejectReason.value })
    })
    if (res.ok) {
      ElMessage.success(`活动「${rejectTarget.value.title}」已驳回`)
      rejectDialogVisible.value = false
      loadPending()
      loadActivities()
    }
  } catch (err) {
    console.error('驳回失败:', err)
    ElMessage.error('驳回失败')
  }
}

const handleDelete = (row) => {
  ElMessageBox.confirm(`确定删除活动「${row.title}」吗？`, '确认删除', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      const res = await fetch(`${API_BASE}/admin/activities/${row.id}`, { method: 'DELETE' })
      if (res.ok) {
        ElMessage.success('删除成功')
        loadActivities()
      }
    } catch (err) {
      console.error('删除失败:', err)
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

const handleBatchDelete = () => {
  ElMessageBox.confirm(`确定删除选中的 ${selectedIds.value.length} 个活动吗？`, '确认批量删除', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      const res = await fetch(`${API_BASE}/admin/activities/batch-delete`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(selectedIds.value)
      })
      if (res.ok) {
        selectedIds.value = []
        ElMessage.success('批量删除成功')
        loadActivities()
      }
    } catch (err) {
      console.error('批量删除失败:', err)
      ElMessage.error('批量删除失败')
    }
  }).catch(() => {})
}

const openAddDialog = () => {
  isEdit.value = false
  resetForm()
  dialogVisible.value = true
}

const openEditDialog = (row) => {
  isEdit.value = true
  Object.assign(activityForm, {
    id: row.id,
    title: row.title,
    category: row.category,
    organizer: row.organizer,
    targetGrade: row.target_grade ? (typeof row.target_grade === 'string' ? row.target_grade.split(',').filter(Boolean) : row.target_grade) : [],
    applyStart: row.apply_start,
    applyEnd: row.apply_end,
    eventStart: row.event_start,
    eventEnd: row.event_end,
    creditHours: row.credit_hours,
    scoreValue: row.score_value,
    location: row.location,
    description: row.description,
    notes: row.notes,
    capacity: row.capacity
  })
  dialogVisible.value = true
}

const resetForm = () => {
  Object.assign(activityForm, {
    id: null, title: '', category: '', organizer: '',
    targetGrade: [], applyStart: '', applyEnd: '', eventStart: '', eventEnd: '',
    creditHours: 2, scoreValue: 5, location: '', description: '', notes: '', capacity: 50
  })
  if (formRef.value) formRef.value.clearValidate()
}

const handleSubmit = async () => {
  if (!formRef.value) return

  await formRef.value.validate(async (valid) => {
    if (valid) {
      submitting.value = true
      try {
        const payload = {
          title: activityForm.title,
          category: activityForm.category,
          organizer: activityForm.organizer,
          target_grade: Array.isArray(activityForm.targetGrade) ? activityForm.targetGrade.join(',') : activityForm.targetGrade,
          apply_start: activityForm.applyStart,
          apply_end: activityForm.applyEnd,
          event_start: activityForm.eventStart,
          event_end: activityForm.eventEnd,
          credit_hours: activityForm.creditHours,
          score_value: activityForm.scoreValue,
          location: activityForm.location,
          description: activityForm.description,
          notes: activityForm.notes,
          capacity: activityForm.capacity
        }

        if (isEdit.value) {
          const res = await fetch(`${API_BASE}/admin/activities/${activityForm.id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
          })
          if (res.ok) ElMessage.success('修改成功')
        } else {
          const res = await fetch(`${API_BASE}/admin/activities?reviewed_by=admin`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
          })
          if (res.ok) ElMessage.success('新增成功')
        }

        submitting.value = false
        dialogVisible.value = false
        resetForm()
        loadActivities()
      } catch (err) {
        submitting.value = false
        console.error('提交失败:', err)
        ElMessage.error('提交失败')
      }
    }
  })
}

const handleLogout = () => {
  localStorage.removeItem('studentInfo')
  router.push('/')
  ElMessage.info('已退出登录')
}

onMounted(() => {
  loadPending()
})
</script>

<style scoped>
.admin-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #0f1419 0%, #1a1f35 30%, #16213e 60%, #1a1f35 100%);
  position: relative;
  overflow: hidden;
}

/* 背景装饰层 */
.bg-decoration {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 0;
}

.ink-cloud {
  position: absolute;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.05) 0%, transparent 70%);
  filter: blur(60px);
  animation: cloudFloat 30s ease-in-out infinite;
}

.cloud-1 {
  width: 500px; height: 180px;
  top: 15%; left: -5%;
  animation-duration: 35s;
}

.cloud-2 {
  width: 350px; height: 120px;
  bottom: 20%; right: -8%;
  animation-duration: 40s;
  animation-delay: -10s;
}

@keyframes cloudFloat {
  0%, 100% { transform: translate(0, 0); }
  25% { transform: translate(60px, -20px); }
  50% { transform: translate(-30px, 15px); }
  75% { transform: translate(40px, 8px); }
}

.bg-grid {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(255, 255, 255, 0.02) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.02) 1px, transparent 1px);
  background-size: 50px 50px;
}

.pattern-overlay {
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg width='50' height='50' viewBox='0 0 50 50' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M25 5l2 6H23l2-6zm0 10l-3 5 3 5-3-5 3-5zm0 18l2 6H23l2-6zm0 10l-3 5 3 5-3-5 3-5z' fill='%23d4a574' fill-opacity='0.03' fill-rule='evenodd'/%3E%3C/svg%3E");
}

/* 顶部导航 */
.admin-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 36px;
  margin: 24px;
  background: linear-gradient(135deg, rgba(15, 25, 35, 0.95) 0%, rgba(26, 31, 53, 0.95) 100%);
  border-radius: 20px;
  box-shadow: 0 6px 24px rgba(0, 0, 0, 0.25);
  border: 1px solid rgba(255, 255, 255, 0.06);
  position: relative;
  z-index: 10;
}

.admin-nav::before {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: 20px;
  padding: 1px;
  background: linear-gradient(135deg, rgba(212, 165, 116, 0.2), transparent, rgba(212, 165, 116, 0.2));
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  pointer-events: none;
}

.nav-left {
  display: flex;
  align-items: center;
  gap: 16px;
  position: relative;
  z-index: 1;
}

.nav-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 50px;
  height: 50px;
  background: linear-gradient(135deg, rgba(212, 165, 116, 0.15), rgba(37, 99, 235, 0.15));
  border-radius: 14px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.nav-title-group {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.nav-title {
  font-size: 22px;
  font-weight: 700;
  letter-spacing: 2px;
  margin: 0;
}

.nav-subtitle {
  font-size: 13px;
  color: rgba(255, 255, 255, 0.5);
  letter-spacing: 1px;
}

.nav-right {
  display: flex;
  align-items: center;
  gap: 18px;
  position: relative;
  z-index: 1;
}

.admin-tag {
  font-size: 13px;
  background: rgba(59, 130, 246, 0.15);
  border-color: rgba(59, 130, 246, 0.3);
  color: #93c5fd;
}

.logout-btn {
  color: rgba(255, 255, 255, 0.7);
  font-size: 14px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  padding: 10px 20px;
  border-radius: 10px;
}

.logout-btn:hover {
  color: #ffffff;
  background: rgba(255, 255, 255, 0.1);
}

/* 统计卡片区域 */
.stats-section {
  padding: 0 24px;
  margin-bottom: 24px;
}

.stat-card {
  background: rgba(255, 255, 255, 0.97);
  border-radius: 20px;
  padding: 24px;
  position: relative;
  overflow: hidden;
  border: 1px solid rgba(0, 0, 0, 0.06);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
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
  transform: translateY(-8px) scale(1.04);
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.15), 0 8px 20px rgba(212, 165, 116, 0.15);
  border-color: #d4a574;
  z-index: 2;
}

.stat-card:hover::before {
  opacity: 1;
}

.stat-card:hover .stat-icon {
  transform: scale(1.1) rotate(-5deg);
}

.stat-icon {
  width: 52px;
  height: 52px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 16px;
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.stat-icon.icon-pending {
  background: linear-gradient(135deg, #fef3c7, #fde68a);
  color: #d97706;
}

.stat-icon.icon-approved {
  background: linear-gradient(135deg, #d1fae5, #a7f3d0);
  color: #059669;
}

.stat-icon.icon-rejected {
  background: linear-gradient(135deg, #fee2e2, #fecaca);
  color: #dc2626;
}

.stat-icon.icon-total {
  background: linear-gradient(135deg, #dbeafe, #bfdbfe);
  color: #2563eb;
}

.stat-content {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}

.stat-value {
  font-size: 36px;
  font-weight: 800;
  color: #0f172a;
  font-variant-numeric: tabular-nums;
}

.stat-label {
  font-size: 14px;
  color: #64748b;
  font-weight: 500;
}

/* Tabs 区域 */
.tabs-section {
  padding: 0 24px 24px;
  position: relative;
  z-index: 1;
}

.admin-tabs {
  background: rgba(255, 255, 255, 0.98);
  border-radius: 20px;
  padding: 28px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(0, 0, 0, 0.05);
}

.admin-tabs :deep(.el-tabs__header) {
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid #f1f5f9;
}

.admin-tabs :deep(.el-tabs__nav-wrap::after) {
  display: none;
}

.admin-tabs :deep(.el-tabs__item) {
  padding: 12px 32px;
  font-size: 15px;
  font-weight: 600;
  color: #64748b;
  border-radius: 12px;
  margin-right: 12px;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.admin-tabs :deep(.el-tabs__item.is-active) {
  background: linear-gradient(135deg, #2563eb, #1d4ed8);
  color: #ffffff;
  box-shadow: 0 4px 14px rgba(37, 99, 235, 0.3);
  transform: scale(1.05);
}

.admin-tabs :deep(.el-tabs__item:hover) {
  color: #2563eb;
  transform: scale(1.05);
}

.admin-tabs :deep(.el-tabs__item.is-active:hover) {
  box-shadow: 0 8px 24px rgba(37, 99, 235, 0.4);
}

/* Tab 头部 */
.tab-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.tab-title {
  font-size: 18px;
  font-weight: 700;
  color: #0f172a;
}

.tab-count {
  font-size: 14px;
  color: #64748b;
  padding: 6px 16px;
  background: #f1f5f9;
  border-radius: 12px;
}

/* 筛选栏 */
.filter-bar {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.search-input {
  width: 260px;
}

.search-input :deep(.el-input__wrapper) {
  border-radius: 12px;
  border: 2px solid #e2e8f0;
  background: #fafbfc;
  transition: all 0.3s;
}

.search-input :deep(.el-input__wrapper:hover) {
  border-color: #94a3b8;
}

.search-input :deep(.el-input__wrapper.is-focus) {
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1);
}

.search-icon {
  color: #94a3b8;
}

.search-btn, .reset-btn {
  border-radius: 12px;
  padding: 10px 24px;
  font-weight: 600;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.search-btn {
  background: linear-gradient(135deg, #2563eb, #1d4ed8);
  border: none;
}

.search-btn:hover {
  transform: translateY(-2px) scale(1.05);
  box-shadow: 0 8px 18px rgba(37, 99, 235, 0.35);
}

.reset-btn:hover {
  transform: translateY(-2px) scale(1.05);
  box-shadow: 0 6px 14px rgba(0, 0, 0, 0.1);
}

/* 操作按钮 */
.action-buttons {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}

.add-btn {
  background: linear-gradient(135deg, #059669, #047857);
  border: none;
  border-radius: 12px;
  padding: 10px 24px;
  font-weight: 600;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.add-btn:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 8px 20px rgba(5, 150, 105, 0.35);
}

.delete-btn {
  border-radius: 12px;
  padding: 10px 24px;
  font-weight: 600;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.delete-btn:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 8px 20px rgba(220, 38, 38, 0.3);
}

.selected-info {
  margin-left: auto;
  font-size: 13px;
  color: #8b9aab;
}

/* 表格 */
.admin-table {
  border-radius: 16px;
  overflow: hidden;
}

.admin-table :deep(.el-table__header-wrapper th) {
  background: linear-gradient(180deg, #f8fafc, #f1f5f9);
  font-weight: 600;
  color: #475569;
  font-size: 13px;
  padding: 16px 12px;
  border-bottom: 2px solid #e2e8f0;
}

.admin-table :deep(.el-table__body-wrapper td) {
  color: #334155;
  font-size: 13px;
  padding: 14px 12px;
}

.admin-table :deep(.el-table__body-wrapper tr) {
  transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.admin-table :deep(.el-table__body-wrapper tr:hover td) {
  background: #eff6ff !important;
}

.admin-table :deep(.el-table--striped .el-table__body tr.el-table__row--striped td) {
  background: #fafbfc;
}

.activity-title {
  font-weight: 600;
  color: #1e293b;
}

.category-tag, .status-tag {
  border-radius: 10px;
  padding: 4px 12px;
}

.score-badge {
  display: inline-block;
  padding: 4px 14px;
  background: linear-gradient(135deg, #e8f4ee, #d1fae5);
  color: #059669;
  border-radius: 12px;
  font-weight: 600;
  font-size: 13px;
}

/* 操作按钮 */
.action-btn {
  display: flex;
  align-items: center;
  gap: 6px;
}

.btn-icon {
  font-size: 14px;
}

.approve-btn:hover {
  color: #059669;
}

.reject-btn:hover {
  color: #dc2626;
}

.edit-btn:hover {
  color: #2563eb;
}

/* 分页 */
.pagination-wrapper {
  display: flex;
  justify-content: flex-end;
  margin-top: 20px;
}

.pagination-wrapper :deep(.el-pagination) {
  padding: 8px;
  background: #f8fafc;
  border-radius: 12px;
}

/* 对话框样式 */
.activity-dialog, .reject-dialog {
  border-radius: 24px;
  overflow: hidden;
}

.activity-dialog :deep(.el-dialog__header),
.reject-dialog :deep(.el-dialog__header) {
  padding: 24px 28px 16px;
  border-bottom: 1px solid #f1f5f9;
}

.activity-dialog :deep(.el-dialog__title),
.reject-dialog :deep(.el-dialog__title) {
  font-size: 20px;
  font-weight: 700;
  color: #1e293b;
}

.activity-dialog :deep(.el-dialog__body),
.reject-dialog :deep(.el-dialog__body) {
  padding: 24px 28px;
}

.activity-dialog :deep(.el-dialog__footer),
.reject-dialog :deep(.el-dialog__footer) {
  padding: 16px 28px 24px;
  border-top: 1px solid #f1f5f9;
}

.dialog-decoration, .dialog-decoration-small {
  position: absolute;
  inset: 0;
  pointer-events: none;
}

.dialog-decoration-small {
  top: 16px;
  left: 16px;
  right: 16px;
  bottom: auto;
}

.dialog-decoration .chinese-corner,
.dialog-decoration-small .chinese-corner {
  width: 24px;
  height: 24px;
}

.activity-form {
  padding: 10px 0;
}

.activity-form :deep(.el-form-item) {
  margin-bottom: 20px;
}

.activity-form :deep(.el-form-item__label) {
  font-weight: 600;
  color: #475569;
  transition: color 0.35s ease;
}

.activity-form :deep(.el-form-item:hover .el-form-item__label) {
  color: #2563eb;
}

.form-input, .form-select {
  border-radius: 12px;
}

.form-input :deep(.el-input__wrapper),
.form-select :deep(.el-input__wrapper) {
  border-radius: 12px;
  border: 2px solid #e2e8f0;
  background: #fafbfc;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.form-input :deep(.el-input__wrapper:hover),
.form-select :deep(.el-input__wrapper:hover) {
  border-color: #2563eb;
  transform: scale(1.02);
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.12);
}

.form-input :deep(.el-input__wrapper.is-focus),
.form-select :deep(.el-input__wrapper.is-focus) {
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.15), 0 6px 18px rgba(37, 99, 235, 0.1);
  transform: scale(1.02);
}

.form-textarea :deep(.el-textarea__inner) {
  border-radius: 12px;
  border: 2px solid #e2e8f0;
  background: #fafbfc;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.form-textarea :deep(.el-textarea__inner:hover) {
  border-color: #2563eb;
  transform: scale(1.01);
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.1);
}

.form-textarea :deep(.el-textarea__inner:focus) {
  border-color: #2563eb;
  box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.15), 0 6px 18px rgba(37, 99, 235, 0.1);
  transform: scale(1.01);
}

.reject-textarea :deep(.el-textarea__inner) {
  border-radius: 12px;
  border: 2px solid #fee2e2;
  background: #fef2f2;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.reject-textarea :deep(.el-textarea__inner:hover) {
  border-color: #dc2626;
  transform: scale(1.01);
  box-shadow: 0 4px 12px rgba(220, 38, 38, 0.1);
}

.reject-textarea :deep(.el-textarea__inner:focus) {
  border-color: #dc2626;
  box-shadow: 0 0 0 4px rgba(220, 38, 38, 0.12), 0 6px 18px rgba(220, 38, 38, 0.1);
}

.dialog-btn {
  border-radius: 12px;
  padding: 12px 32px;
  font-weight: 600;
  font-size: 14px;
  transition: all 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.submit-btn {
  background: linear-gradient(135deg, #2563eb, #1d4ed8);
  border: none;
}

.submit-btn:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 10px 24px rgba(37, 99, 235, 0.4);
}

.cancel-btn {
  border-color: #e2e8f0;
  color: #64748b;
}

.cancel-btn:hover {
  background: #f8fafc;
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.1);
}

.reject-btn {
  background: linear-gradient(135deg, #dc2626, #b91c1c);
  border: none;
}

.reject-btn:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 10px 24px rgba(220, 38, 38, 0.4);
}

/* 响应式 */
@media (max-width: 1024px) {
  .admin-nav {
    padding: 16px 20px;
    margin: 16px;
  }
  .nav-title {
    font-size: 18px;
  }
  .stats-section {
    padding: 0 16px;
  }
  .tabs-section {
    padding: 0 16px 16px;
  }
  .admin-tabs {
    padding: 20px;
  }
  .filter-bar {
    flex-direction: column;
    align-items: stretch;
  }
  .search-input {
    width: 100%;
  }
}
</style>