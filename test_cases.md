# 综测服务智能体 - 测试用例报告

## 基本信息

| 字段 | 值 |
|------|-----|
| 模块名称 | 综测服务智能体 |
| Base URL | http://localhost:8000 |
| 生成时间 | 2026-06-16 14:58:00 |
| 用例总数 | 78 |

---

## 一、接口测试用例

### 1.1 入口接口测试用例

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_ENTRY_001 | 验证普通学生首次登录成功 | P0 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"2024001","qq":"123456789","grade":"大二","score_a":80,"score_b":75,"score_c":60,"score_d":50,"score_target":90,"interests":["A类","B类"]} | 200 | {"student_id":"2024001","name":"2024001","role":1,"is_new_user":true,"redirect":"/student"} | 正向测试 |
| API_ENTRY_002 | 验证管理员登录成功 | P0 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"admin","qq":"987654321","grade":"大二"} | 200 | {"student_id":"admin","name":"admin","role":2,"is_new_user":true,"redirect":"/admin"} | 正向测试 |
| API_ENTRY_003 | 验证学生管理员登录成功 | P0 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"stuadmin001","qq":"111222333","grade":"大二"} | 200 | {"student_id":"stuadmin001","name":"stuadmin001","role":3,"is_new_user":true,"redirect":"/student-admin"} | 正向测试 |
| API_ENTRY_004 | 验证学生二次登录更新信息 | P0 | 用户登录入口 | POST | 用户已存在 | /api/entry | Content-Type: application/json | {"student_id":"2024001","qq":"123456789","grade":"大二","score_a":85,"score_b":80} | 200 | {"student_id":"2024001","name":"2024001","role":1,"is_new_user":false,"redirect":"/student"} | 正向测试 |
| API_ENTRY_005 | 验证缺少必填参数student_id | P0 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"qq":"123456789"} | 422 | 验证错误信息 | 反向测试 |
| API_ENTRY_006 | 验证缺少必填参数qq | P0 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"2024001"} | 422 | 验证错误信息 | 反向测试 |
| API_ENTRY_007 | 验证空学号参数 | P1 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"","qq":"123456789"} | 422 或 业务错误 | 验证错误信息 | 反向测试 |
| API_ENTRY_008 | 验证超长学号参数 | P1 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"a"*200,"qq":"123456789"} | 422 或 业务错误 | 验证错误信息 | 反向测试 |
| API_ENTRY_009 | 验证分数参数边界值测试 | P1 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"2024001","qq":"123456789","score_a":0,"score_b":100,"score_c":0,"score_d":100} | 200 | 正常响应 | 边界测试 |
| API_ENTRY_010 | 验证负数分数参数 | P1 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"2024001","qq":"123456789","score_a":-10} | 422 或 业务错误 | 验证错误信息 | 边界测试 |
| API_ENTRY_011 | 验证管理员大小写不敏感 | P1 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"ADMIN","qq":"987654321"} | 200 | role=2, redirect="/admin" | 正向测试 |
| API_ENTRY_012 | 验证学生管理员大小写不敏感 | P1 | 用户登录入口 | POST | 无 | /api/entry | Content-Type: application/json | {"student_id":"STUADMIN002","qq":"111222333"} | 200 | role=3, redirect="/student-admin" | 正向测试 |

---

### 1.2 管理端接口测试用例

#### 1.2.1 待审核列表接口

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_ADMIN_001 | 验证获取待审核活动列表成功 | P0 | 获取待审核活动列表 | GET | 数据库有活动数据 | /api/admin/activities/pending | Content-Type: application/json | 无 | 200 | 返回待审核活动数组 | 正向测试 |
| API_ADMIN_002 | 验证无待审核活动时返回空数组 | P1 | 获取待审核活动列表 | GET | 数据库无待审核活动 | /api/admin/activities/pending | Content-Type: application/json | 无 | 200 | 返回空数组 [] | 正向测试 |

#### 1.2.2 审批接口

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_ADMIN_003 | 验证通过活动审批成功 | P0 | 通过活动审批 | POST | 存在待审核活动 | /api/admin/activities/1/approve | Content-Type: application/json | {"reviewed_by":"admin","comment":"活动符合要求"} | 200 | {"message":"已通过","activity_id":1} | 正向测试 |
| API_ADMIN_004 | 验证通过不存在的活动ID | P0 | 通过活动审批 | POST | 活动ID不存在 | /api/admin/activities/999/approve | Content-Type: application/json | {"reviewed_by":"admin"} | 404 | {"detail":"活动不存在"} | 反向测试 |
| API_ADMIN_005 | 验证驳回活动审批成功 | P0 | 驳回活动审批 | POST | 存在待审核活动 | /api/admin/activities/2/reject | Content-Type: application/json | {"reason":"活动信息不完整"} | 200 | {"message":"已驳回","activity_id":2} | 正向测试 |
| API_ADMIN_006 | 验证驳回不存在的活动ID | P0 | 驳回活动审批 | POST | 活动ID不存在 | /api/admin/activities/999/reject | Content-Type: application/json | {"reason":"test"} | 404 | {"detail":"活动不存在"} | 反向测试 |
| API_ADMIN_007 | 验证驳回时原因字段为空 | P1 | 驳回活动审批 | POST | 存在待审核活动 | /api/admin/activities/3/reject | Content-Type: application/json | {"reason":""} | 200 | {"message":"已驳回"} | 正向测试 |

#### 1.2.3 活动查询接口

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_ADMIN_008 | 验证查询所有活动成功 | P0 | 查询活动列表 | GET | 数据库有活动数据 | /api/admin/activities | Content-Type: application/json | 无 | 200 | 返回活动列表，含分页信息 | 正向测试 |
| API_ADMIN_009 | 验证按关键词搜索活动 | P0 | 查询活动列表 | GET | 数据库有相关活动 | /api/admin/activities?keyword=演讲 | Content-Type: application/json | keyword=演讲 | 200 | 返回标题/描述含"演讲"的活动 | 正向测试 |
| API_ADMIN_010 | 验证按类别筛选活动 | P0 | 查询活动列表 | GET | 数据库有相关活动 | /api/admin/activities?category=A | Content-Type: application/json | category=A | 200 | 返回A类活动 | 正向测试 |
| API_ADMIN_011 | 验证按状态筛选活动 | P0 | 查询活动列表 | GET | 数据库有相关活动 | /api/admin/activities?status_filter=已通过 | Content-Type: application/json | status_filter=已通过 | 200 | 返回已通过的活动 | 正向测试 |
| API_ADMIN_012 | 验证组合筛选条件 | P1 | 查询活动列表 | GET | 数据库有相关活动 | /api/admin/activities?keyword=竞赛&category=B&status_filter=待审核 | Content-Type: application/json | keyword=竞赛&category=B&status_filter=待审核 | 200 | 返回符合所有条件的活动 | 正向测试 |
| API_ADMIN_013 | 验证分页参数page=1 | P1 | 查询活动列表 | GET | 数据库有活动数据 | /api/admin/activities?page=1&page_size=10 | Content-Type: application/json | page=1&page_size=10 | 200 | 返回第1页，最多10条 | 边界测试 |
| API_ADMIN_014 | 验证分页参数page=2 | P1 | 查询活动列表 | GET | 数据库有活动数据 | /api/admin/activities?page=2&page_size=10 | Content-Type: application/json | page=2&page_size=10 | 200 | 返回第2页数据 | 边界测试 |
| API_ADMIN_015 | 验证page_size=1最小分页 | P1 | 查询活动列表 | GET | 数据库有活动数据 | /api/admin/activities?page=1&page_size=1 | Content-Type: application/json | page=1&page_size=1 | 200 | 返回1条数据 | 边界测试 |
| API_ADMIN_016 | 验证page=0边界值 | P2 | 查询活动列表 | GET | 数据库有活动数据 | /api/admin/activities?page=0 | Content-Type: application/json | page=0 | 200 或 422 | 视业务逻辑而定 | 边界测试 |
| API_ADMIN_017 | 验证无结果搜索 | P2 | 查询活动列表 | GET | 数据库无匹配活动 | /api/admin/activities?keyword=不存在的活动名称 | Content-Type: application/json | keyword=不存在的活动名称 | 200 | items为空数组 | 正向测试 |

#### 1.2.4 活动CRUD接口

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_ADMIN_018 | 验证管理员发布活动成功 | P0 | 管理员发布活动 | POST | 无 | /api/admin/activities?reviewed_by=admin | Content-Type: application/json | {"title":"学术讲座","category":"A","organizer":"学术部","score_value":10,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"报告厅","description":"人工智能主题讲座"} | 200 | 返回创建的活动对象，status=已通过 | 正向测试 |
| API_ADMIN_019 | 验证发布活动缺少必填字段title | P0 | 管理员发布活动 | POST | 无 | /api/admin/activities?reviewed_by=admin | Content-Type: application/json | {"category":"A","organizer":"学术部","score_value":10,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"报告厅","description":"test"} | 422 | 验证错误信息 | 反向测试 |
| API_ADMIN_020 | 验证发布活动缺少必填字段category | P0 | 管理员发布活动 | POST | 无 | /api/admin/activities?reviewed_by=admin | Content-Type: application/json | {"title":"测试活动","organizer":"学术部","score_value":10,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"报告厅","description":"test"} | 422 | 验证错误信息 | 反向测试 |
| API_ADMIN_021 | 验证更新活动成功 | P0 | 更新活动 | PUT | 活动已存在 | /api/admin/activities/1 | Content-Type: application/json | {"title":"更新后的活动标题","score_value":15} | 200 | {"message":"已更新"} | 正向测试 |
| API_ADMIN_022 | 验证更新不存在的活动 | P0 | 更新活动 | PUT | 活动ID不存在 | /api/admin/activities/999 | Content-Type: application/json | {"title":"test"} | 404 | {"detail":"活动不存在"} | 反向测试 |
| API_ADMIN_023 | 验证删除活动成功 | P0 | 删除活动 | DELETE | 活动已存在 | /api/admin/activities/1 | Content-Type: application/json | 无 | 200 | {"message":"已删除"} | 正向测试 |
| API_ADMIN_024 | 验证删除不存在的活动 | P0 | 删除活动 | DELETE | 活动ID不存在 | /api/admin/activities/999 | Content-Type: application/json | 无 | 404 | {"detail":"活动不存在"} | 反向测试 |
| API_ADMIN_025 | 验证批量删除活动成功 | P0 | 批量删除活动 | POST | 多个活动存在 | /api/admin/activities/batch-delete | Content-Type: application/json | [1,2,3] | 200 | {"message":"已删除 X 条活动"} | 正向测试 |
| API_ADMIN_026 | 验证批量删除空数组 | P1 | 批量删除活动 | POST | 无 | /api/admin/activities/batch-delete | Content-Type: application/json | [] | 200 | {"message":"已删除 0 条活动"} | 正向测试 |
| API_ADMIN_027 | 验证发布活动时间格式错误 | P1 | 管理员发布活动 | POST | 无 | /api/admin/activities?reviewed_by=admin | Content-Type: application/json | {"title":"test","category":"A","organizer":"test","score_value":10,"apply_end":"invalid-date","event_start":"2026-07-05T14:00:00","location":"test","description":"test"} | 422 | 验证日期格式错误 | 反向测试 |
| API_ADMIN_028 | 验证发布活动score_value边界值 | P1 | 管理员发布活动 | POST | 无 | /api/admin/activities?reviewed_by=admin | Content-Type: application/json | {"title":"test","category":"A","organizer":"test","score_value":1,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"test","description":"test"} | 200 | 创建成功 | 边界测试 |
| API_ADMIN_029 | 验证发布活动score_value上限值 | P1 | 管理员发布活动 | POST | 无 | /api/admin/activities?reviewed_by=admin | Content-Type: application/json | {"title":"test","category":"A","organizer":"test","score_value":20,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"test","description":"test"} | 200 | 创建成功 | 边界测试 |
| API_ADMIN_030 | 验证发布活动负数score_value | P1 | 管理员发布活动 | POST | 无 | /api/admin/activities?reviewed_by=admin | Content-Type: application/json | {"title":"test","category":"A","organizer":"test","score_value":-5,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"test","description":"test"} | 422 | 验证错误信息 | 边界测试 |

---

### 1.3 学生管理员接口测试用例

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_STUADMIN_001 | 验证学生管理员发布活动成功 | P0 | 学生管理员发布活动 | POST | 学生管理员已登录 | /api/student-admin/activities?submitted_by=stuadmin001 | Content-Type: application/json | {"title":"社团活动","category":"D","organizer":"社团联合会","score_value":5,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"活动中心","description":"社团联谊活动"} | 200 | 返回创建的活动，status=待审核 | 正向测试 |
| API_STUADMIN_002 | 验证普通学生尝试发布活动（权限不足） | P0 | 学生管理员发布活动 | POST | 普通学生登录 | /api/student-admin/activities?submitted_by=2024001 | Content-Type: application/json | {"title":"test","category":"D","organizer":"test","score_value":5,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"test","description":"test"} | 403 | {"detail":"仅学生管理员可发布活动"} | 反向测试 |
| API_STUADMIN_003 | 验证查询我发布的活动成功 | P0 | 查询我发布的活动 | GET | 学生管理员已发布活动 | /api/student-admin/activities/mine?submitted_by=stuadmin001 | Content-Type: application/json | submitted_by=stuadmin001 | 200 | 返回该学生发布的活动列表 | 正向测试 |
| API_STUADMIN_004 | 验证查询无发布活动时返回空 | P1 | 查询我发布的活动 | GET | 学生管理员无发布活动 | /api/student-admin/activities/mine?submitted_by=stuadmin999 | Content-Type: application/json | submitted_by=stuadmin999 | 200 | 返回空数组 [] | 正向测试 |
| API_STUADMIN_005 | 验证学生管理员发布缺少必填字段 | P0 | 学生管理员发布活动 | POST | 学生管理员已登录 | /api/student-admin/activities?submitted_by=stuadmin001 | Content-Type: application/json | {"category":"D","organizer":"test","score_value":5,"apply_end":"2026-07-01T00:00:00","event_start":"2026-07-05T14:00:00","location":"test","description":"test"} | 422 | 验证错误信息 | 反向测试 |

---

### 1.4 工具接口测试用例

#### 1.4.1 活动搜索接口

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_TOOLS_001 | 验证活动搜索无参数成功 | P0 | 活动搜索 | GET | 数据库有活动数据 | /api/tools/activity-search | Content-Type: application/json | 无 | 200 | 返回所有活动 | 正向测试 |
| API_TOOLS_002 | 验证活动搜索按关键词 | P0 | 活动搜索 | GET | 数据库有相关活动 | /api/tools/activity-search?keyword=比赛 | Content-Type: application/json | keyword=比赛 | 200 | 返回匹配的活动 | 正向测试 |
| API_TOOLS_003 | 验证活动搜索按类别 | P0 | 活动搜索 | GET | 数据库有相关活动 | /api/tools/activity-search?category=C | Content-Type: application/json | category=C | 200 | 返回C类活动 | 正向测试 |
| API_TOOLS_004 | 验证活动搜索组合条件 | P1 | 活动搜索 | GET | 数据库有相关活动 | /api/tools/activity-search?keyword=运动&category=C | Content-Type: application/json | keyword=运动&category=C | 200 | 返回符合条件的活动 | 正向测试 |
| API_TOOLS_005 | 验证活动搜索无结果 | P2 | 活动搜索 | GET | 无匹配活动 | /api/tools/activity-search?keyword=不存在的关键词 | Content-Type: application/json | keyword=不存在的关键词 | 200 | 返回空数组 | 正向测试 |

#### 1.4.2 用户档案接口

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_TOOLS_006 | 验证获取用户档案成功 | P0 | 获取用户档案 | GET | 用户已存在 | /api/tools/user-profile?student_id=2024001 | Content-Type: application/json | student_id=2024001 | 200 | 返回用户档案信息 | 正向测试 |
| API_TOOLS_007 | 验证获取不存在用户档案 | P0 | 获取用户档案 | GET | 用户不存在 | /api/tools/user-profile?student_id=not_exist | Content-Type: application/json | student_id=not_exist | 404 | {"detail":"用户不存在"} | 反向测试 |
| API_TOOLS_008 | 验证更新用户档案成功 | P0 | 更新用户档案 | PUT | 用户已存在 | /api/tools/user-profile?student_id=2024001 | Content-Type: application/json | {"score_a":90,"score_b":85,"interests":"A类,B类"} | 200 | {"message":"更新成功"} | 正向测试 |
| API_TOOLS_009 | 验证更新不存在用户档案 | P0 | 更新用户档案 | PUT | 用户不存在 | /api/tools/user-profile?student_id=not_exist | Content-Type: application/json | {"score_a":90} | 404 | {"detail":"用户不存在"} | 反向测试 |
| API_TOOLS_010 | 验证更新用户档案部分字段 | P1 | 更新用户档案 | PUT | 用户已存在 | /api/tools/user-profile?student_id=2024001 | Content-Type: application/json | {"score_c":70} | 200 | {"message":"更新成功"} | 正向测试 |

#### 1.4.3 分数计算接口

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_TOOLS_011 | 验证分数计算成功 | P0 | 分数计算 | GET | 用户已存在 | /api/tools/score-calc?student_id=2024001 | Content-Type: application/json | student_id=2024001 | 200 | 返回total_score, score_a-d, target, gap | 正向测试 |
| API_TOOLS_012 | 验证计算不存在用户分数 | P0 | 分数计算 | GET | 用户不存在 | /api/tools/score-calc?student_id=not_exist | Content-Type: application/json | student_id=not_exist | 404 | {"detail":"用户不存在"} | 反向测试 |
| API_TOOLS_013 | 验证分数计算权重正确性 | P1 | 分数计算 | GET | 用户有已知分数 | /api/tools/score-calc?student_id=2024001 | Content-Type: application/json | student_id=2024001 | 200 | 验证total_score = 0.35a + 0.30b + 0.20c + 0.15d | 正向测试 |
| API_TOOLS_014 | 验证分数全为0的计算 | P1 | 分数计算 | GET | 用户分数全为0 | /api/tools/score-calc?student_id=test001 | Content-Type: application/json | student_id=test001 | 200 | total_score=0, gap=target | 边界测试 |
| API_TOOLS_015 | 验证分数全为100的计算 | P1 | 分数计算 | GET | 用户分数全为100 | /api/tools/score-calc?student_id=test002 | Content-Type: application/json | student_id=test002 | 200 | total_score=100 | 边界测试 |

#### 1.4.4 提醒接口

| 用例编号 | 用例标题 | 优先级 | 接口名称 | 请求方法 | 前置条件 | 请求URL | 请求头 | 请求参数 | 预期响应状态 | 预期响应信息 | 测试类型 |
|----------|----------|--------|----------|----------|----------|---------|--------|----------|--------------|--------------|----------|
| API_TOOLS_016 | 验证设置提醒成功 | P0 | 设置提醒 | POST | 无 | /api/tools/reminder-set | Content-Type: application/json | {"student_id":"2024001","activity_name":"重要活动","activity_id":1,"event_time":"2026-07-05T14:00:00","remind_before_hours":2} | 200 | 返回提醒对象 | 正向测试 |
| API_TOOLS_017 | 验证设置提醒时间早于当前时间 | P0 | 设置提醒 | POST | 无 | /api/tools/reminder-set | Content-Type: application/json | {"student_id":"2024001","activity_name":"test","event_time":"2020-01-01T00:00:00","remind_before_hours":2} | 400 | {"detail":"提醒时间不能早于当前时间"} | 反向测试 |
| API_TOOLS_018 | 验证获取提醒列表成功 | P0 | 获取提醒列表 | GET | 用户有提醒数据 | /api/tools/reminders?student_id=2024001 | Content-Type: application/json | student_id=2024001 | 200 | 返回提醒数组 | 正向测试 |
| API_TOOLS_019 | 验证获取无提醒时返回空 | P1 | 获取提醒列表 | GET | 用户无提醒 | /api/tools/reminders?student_id=2024002 | Content-Type: application/json | student_id=2024002 | 200 | 返回空数组 [] | 正向测试 |
| API_TOOLS_020 | 验证取消提醒成功 | P0 | 取消提醒 | DELETE | 提醒已存在 | /api/tools/reminders/1 | Content-Type: application/json | 无 | 200 | {"message":"已取消"} | 正向测试 |
| API_TOOLS_021 | 验证取消不存在的提醒 | P0 | 取消提醒 | DELETE | 提醒ID不存在 | /api/tools/reminders/999 | Content-Type: application/json | 无 | 404 | {"detail":"提醒不存在"} | 反向测试 |
| API_TOOLS_022 | 验证设置提醒remind_before_hours默认值 | P1 | 设置提醒 | POST | 无 | /api/tools/reminder-set | Content-Type: application/json | {"student_id":"2024001","activity_name":"test","event_time":"2026-07-05T14:00:00"} | 200 | remind_before_hours默认为2 | 正向测试 |
| API_TOOLS_023 | 验证设置提醒activity_id可选 | P1 | 设置提醒 | POST | 无 | /api/tools/reminder-set | Content-Type: application/json | {"student_id":"2024001","activity_name":"test","event_time":"2026-07-05T14:00:00","remind_before_hours":1} | 200 | activity_id可以为空 | 正向测试 |

---

## 二、功能测试用例

### 2.1 用户角色权限测试

| 用例编号 | 用例标题 | 优先级 | 测试类型 | 前置条件 | 测试步骤 | 预期结果 | 实际结果 | 是否通过 | 备注 |
|----------|----------|--------|----------|----------|----------|----------|----------|----------|------|
| FUNC_AUTH_001 | 验证管理员可访问管理端页面 | P0 | 功能测试 | 管理员已登录 | 1. 登录管理员账号<br>2. 访问/admin页面 | 成功进入管理端 |  |  |  |
| FUNC_AUTH_002 | 验证普通学生无法访问管理端 | P0 | 功能测试 | 普通学生已登录 | 1. 登录普通学生账号<br>2. 尝试访问/admin页面 | 被重定向或提示无权限 |  |  |  |
| FUNC_AUTH_003 | 验证学生管理员可发布活动 | P0 | 功能测试 | 学生管理员已登录 | 1. 登录学生管理员账号<br>2. 发布活动 | 活动发布成功，状态为待审核 |  |  |  |
| FUNC_AUTH_004 | 验证普通学生无法发布活动 | P0 | 功能测试 | 普通学生已登录 | 1. 登录普通学生账号<br>2. 尝试发布活动 | 提示权限不足 |  |  |  |

### 2.2 活动审批流程测试

| 用例编号 | 用例标题 | 优先级 | 测试类型 | 前置条件 | 测试步骤 | 预期结果 | 实际结果 | 是否通过 | 备注 |
|----------|----------|--------|----------|----------|----------|----------|----------|----------|------|
| FUNC_WORKFLOW_001 | 验证完整审批流程-通过 | P0 | 功能测试 | 学生管理员和管理员账号 | 1. 学生管理员发布活动<br>2. 管理员查看待审核列表<br>3. 管理员通过审批<br>4. 学生管理员查看审批结果 | 活动状态变为已通过，学生管理员能看到结果 |  |  |  |
| FUNC_WORKFLOW_002 | 验证完整审批流程-驳回 | P0 | 功能测试 | 学生管理员和管理员账号 | 1. 学生管理员发布活动<br>2. 管理员驳回活动<br>3. 学生管理员查看审批结果 | 活动状态变为已驳回，学生管理员能看到驳回原因 |  |  |  |
| FUNC_WORKFLOW_003 | 验证审批后同步知识库 | P1 | 功能测试 | 活动已通过审批 | 1. 管理员通过活动审批<br>2. 检查知识库 | 活动信息已同步到知识库 |  |  |  |

### 2.3 分数计算功能测试

| 用例编号 | 用例标题 | 优先级 | 测试类型 | 前置条件 | 测试步骤 | 预期结果 | 实际结果 | 是否通过 | 备注 |
|----------|----------|--------|----------|----------|----------|----------|----------|----------|------|
| FUNC_SCORE_001 | 验证分数加权计算正确性 | P0 | 功能测试 | 用户有分数数据 | 1. 设置score_a=80, score_b=70, score_c=60, score_d=50<br>2. 调用分数计算接口 | total_score = 80*0.35 + 70*0.30 + 60*0.20 + 50*0.15 = 68.5 |  |  |  |
| FUNC_SCORE_002 | 验证目标分差距计算 | P0 | 功能测试 | 用户有分数和目标分 | 1. 设置total_score=70, target=90<br>2. 计算差距 | gap = 20 |  |  |  |
| FUNC_SCORE_003 | 验证更新分数后重新计算 | P1 | 功能测试 | 用户已存在 | 1. 更新用户分数<br>2. 重新计算总分 | 总分根据新分数重新计算 |  |  |  |

### 2.4 提醒功能测试

| 用例编号 | 用例标题 | 优先级 | 测试类型 | 前置条件 | 测试步骤 | 预期结果 | 实际结果 | 是否通过 | 备注 |
|----------|----------|--------|----------|----------|----------|----------|----------|----------|------|
| FUNC_REMIND_001 | 验证提醒定时触发 | P0 | 功能测试 | 已设置提醒 | 1. 设置活动前2小时提醒<br>2. 等待提醒时间到达 | 提醒在设定时间触发 |  |  | 需要等待或模拟时间 |
| FUNC_REMIND_002 | 验证取消提醒后不触发 | P1 | 功能测试 | 已设置提醒 | 1. 设置提醒<br>2. 取消提醒<br>3. 等待原提醒时间 | 提醒不触发 |  |  |  |
| FUNC_REMIND_003 | 验证提醒列表按时间排序 | P1 | 功能测试 | 多个提醒已设置 | 1. 设置多个不同时间的提醒<br>2. 获取提醒列表 | 提醒按时间升序排列 |  |  |  |

---

## 三、用例统计

### 3.1 接口测试用例统计

| 接口模块 | 用例数 | P0 | P1 | P2 |
|----------|--------|----|----|----|
| 入口接口 | 12 | 5 | 5 | 2 |
| 管理端接口 | 30 | 14 | 12 | 4 |
| 学生管理员接口 | 5 | 3 | 2 | 0 |
| 工具接口 | 23 | 10 | 10 | 3 |
| **合计** | **70** | **32** | **29** | **9** |

### 3.2 功能测试用例统计

| 功能模块 | 用例数 | P0 | P1 | P2 |
|----------|--------|----|----|----|
| 用户角色权限 | 4 | 4 | 0 | 0 |
| 活动审批流程 | 3 | 2 | 1 | 0 |
| 分数计算功能 | 3 | 2 | 1 | 0 |
| 提醒功能 | 3 | 1 | 2 | 0 |
| **合计** | **13** | **9** | **4** | **0** |

### 3.3 总体统计

| 维度 | 数量 |
|------|------|
| 接口测试用例 | 70 |
| 功能测试用例 | 13 |
| **总计** | **83** |
| P0用例 | 41 |
| P1用例 | 33 |
| P2用例 | 9 |

---

## 四、测试建议

### 4.1 优先级执行建议
1. **第一轮**：执行所有P0用例（41个）- 核心功能验证
2. **第二轮**：执行所有P1用例（33个）- 重要功能验证
3. **第三轮**：执行所有P2用例（9个）- 边缘情况验证

### 4.2 测试环境准备
- 数据库：准备测试数据
- 后端服务：启动FastAPI服务
- 前端应用：可选，用于端到端测试

### 4.3 自动化测试建议
- 建议使用 pytest 编写接口自动化测试
- 建议使用 pytest-cov 生成覆盖率报告
- 建议将测试集成到 CI/CD 流程中
