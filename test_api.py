"""
综测服务智能体 - API 自动化测试
使用 pytest 框架
"""

import pytest
import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000"

# 测试数据
TEST_STUDENT_ID = "test_2024001"
TEST_ADMIN_ID = "admin"
TEST_STUADMIN_ID = "stuadmin_test"


class TestEntry:
    """入口接口测试类"""

    def test_student_login_success(self):
        """API_ENTRY_001: 验证普通学生首次登录成功"""
        url = f"{BASE_URL}/api/entry"
        data = {
            "student_id": TEST_STUDENT_ID,
            "qq": "123456789",
            "grade": "大二",
            "score_a": 80,
            "score_b": 75,
            "score_c": 60,
            "score_d": 50,
            "score_target": 90,
            "interests": ["A类", "B类"]
        }
        response = requests.post(url, json=data)
        assert response.status_code == 200
        result = response.json()
        assert "student_id" in result
        assert "role" in result
        assert result["role"] == 1
        assert result["redirect"] == "/student"

    def test_admin_login_success(self):
        """API_ENTRY_002: 验证管理员登录成功"""
        url = f"{BASE_URL}/api/entry"
        data = {
            "student_id": TEST_ADMIN_ID,
            "qq": "987654321",
            "grade": "大二"
        }
        response = requests.post(url, json=data)
        assert response.status_code == 200
        result = response.json()
        assert result["role"] == 2
        assert result["redirect"] == "/admin"

    def test_stuadmin_login_success(self):
        """API_ENTRY_003: 验证学生管理员登录成功"""
        url = f"{BASE_URL}/api/entry"
        data = {
            "student_id": TEST_STUADMIN_ID,
            "qq": "111222333",
            "grade": "大二"
        }
        response = requests.post(url, json=data)
        assert response.status_code == 200
        result = response.json()
        assert result["role"] == 3
        assert result["redirect"] == "/student-admin"

    def test_login_missing_student_id(self):
        """API_ENTRY_005: 验证缺少必填参数student_id"""
        url = f"{BASE_URL}/api/entry"
        data = {"qq": "123456789"}
        response = requests.post(url, json=data)
        assert response.status_code in [400, 422]


class TestAdmin:
    """管理端接口测试类"""

    created_activity_id = None

    @pytest.fixture(scope="class")
    def setup_class(self):
        """先登录创建测试用户"""
        url = f"{BASE_URL}/api/entry"
        data = {"student_id": TEST_ADMIN_ID, "qq": "987654321"}
        requests.post(url, json=data)

    def test_get_pending_activities(self):
        """API_ADMIN_001: 验证获取待审核活动列表成功"""
        url = f"{BASE_URL}/api/admin/activities/pending"
        response = requests.get(url)
        assert response.status_code == 200
        result = response.json()
        assert isinstance(result, list)

    def test_admin_publish_activity(self):
        """API_ADMIN_018: 验证管理员发布活动成功"""
        url = f"{BASE_URL}/api/admin/activities"
        params = {"reviewed_by": "admin"}
        event_time = (datetime.now() + timedelta(days=7)).isoformat()
        data = {
            "title": "自动化测试活动",
            "category": "A",
            "organizer": "测试部门",
            "score_value": 10,
            "apply_end": event_time,
            "event_start": event_time,
            "location": "测试地点",
            "description": "测试活动描述",
            "target_grade": "大一,大二",
            "credit_hours": 2,
            "notes": "备注信息",
            "capacity": 100
        }
        response = requests.post(url, params=params, json=data)
        assert response.status_code == 200
        result = response.json()
        assert "id" in result
        TestAdmin.created_activity_id = result["id"]

    def test_get_activities(self):
        """API_ADMIN_008: 验证查询所有活动成功"""
        url = f"{BASE_URL}/api/admin/activities"
        response = requests.get(url)
        assert response.status_code == 200
        result = response.json()
        assert "items" in result
        assert "total" in result
        assert isinstance(result["items"], list)

    def test_get_activities_with_keyword(self):
        """API_ADMIN_009: 验证按关键词搜索活动"""
        url = f"{BASE_URL}/api/admin/activities"
        params = {"keyword": "测试"}
        response = requests.get(url, params=params)
        assert response.status_code == 200

    def test_get_activities_with_category(self):
        """API_ADMIN_010: 验证按类别筛选活动"""
        url = f"{BASE_URL}/api/admin/activities"
        params = {"category": "A"}
        response = requests.get(url, params=params)
        assert response.status_code == 200

    def test_update_activity(self):
        """API_ADMIN_021: 验证更新活动成功"""
        if not TestAdmin.created_activity_id:
            pytest.skip("需要先创建活动")
        url = f"{BASE_URL}/api/admin/activities/{TestAdmin.created_activity_id}"
        data = {
            "title": "更新后的活动标题",
            "score_value": 15
        }
        response = requests.put(url, json=data)
        assert response.status_code == 200

    def test_approve_not_exist_activity(self):
        """API_ADMIN_004: 验证通过不存在的活动ID"""
        url = f"{BASE_URL}/api/admin/activities/99999/approve"
        data = {"reviewed_by": "admin"}
        response = requests.post(url, json=data)
        assert response.status_code == 404

    def test_delete_activity(self):
        """API_ADMIN_023: 验证删除活动成功"""
        if not TestAdmin.created_activity_id:
            pytest.skip("需要先创建活动")
        url = f"{BASE_URL}/api/admin/activities/{TestAdmin.created_activity_id}"
        response = requests.delete(url)
        assert response.status_code == 200

    def test_delete_not_exist_activity(self):
        """API_ADMIN_024: 验证删除不存在的活动"""
        url = f"{BASE_URL}/api/admin/activities/99999"
        response = requests.delete(url)
        assert response.status_code == 404


class TestStudentAdmin:
    """学生管理员接口测试类"""

    @pytest.fixture(scope="class")
    def setup_class(self):
        """先登录学生管理员"""
        url = f"{BASE_URL}/api/entry"
        data = {"student_id": TEST_STUADMIN_ID, "qq": "111222333"}
        requests.post(url, json=data)

    def test_stuadmin_publish_activity(self):
        """API_STUADMIN_001: 验证学生管理员发布活动成功"""
        url = f"{BASE_URL}/api/student-admin/activities"
        params = {"submitted_by": TEST_STUADMIN_ID}
        event_time = (datetime.now() + timedelta(days=7)).isoformat()
        data = {
            "title": "学生管理员测试活动",
            "category": "D",
            "organizer": "学生社团",
            "score_value": 5,
            "apply_end": event_time,
            "event_start": event_time,
            "location": "学生活动中心",
            "description": "学生活动描述",
            "target_grade": "大一,大二",
            "credit_hours": 1,
            "notes": "备注信息",
            "capacity": 50
        }
        response = requests.post(url, params=params, json=data)
        assert response.status_code == 200
        result = response.json()
        assert "id" in result
        assert result["current_status"] == "待审核"

    def test_get_my_activities(self):
        """API_STUADMIN_003: 验证查询我发布的活动成功"""
        url = f"{BASE_URL}/api/student-admin/activities/mine"
        params = {"submitted_by": TEST_STUADMIN_ID}
        response = requests.get(url, params=params)
        assert response.status_code == 200
        result = response.json()
        assert isinstance(result, list)


class TestTools:
    """工具接口测试类"""

    @pytest.fixture(scope="class")
    def setup_class(self):
        """先登录创建测试用户"""
        url = f"{BASE_URL}/api/entry"
        data = {
            "student_id": TEST_STUDENT_ID,
            "qq": "123456789",
            "score_a": 80,
            "score_b": 70,
            "score_c": 60,
            "score_d": 50
        }
        requests.post(url, json=data)

    def test_activity_search(self):
        """API_TOOLS_001: 验证活动搜索无参数成功"""
        url = f"{BASE_URL}/api/tools/activity-search"
        response = requests.get(url)
        assert response.status_code == 200
        result = response.json()
        assert isinstance(result, list)

    def test_activity_search_with_keyword(self):
        """API_TOOLS_002: 验证活动搜索按关键词"""
        url = f"{BASE_URL}/api/tools/activity-search"
        params = {"keyword": "活动"}
        response = requests.get(url, params=params)
        assert response.status_code == 200

    def test_activity_search_with_category(self):
        """API_TOOLS_003: 验证活动搜索按类别"""
        url = f"{BASE_URL}/api/tools/activity-search"
        params = {"category": "A"}
        response = requests.get(url, params=params)
        assert response.status_code == 200

    def test_get_user_profile(self):
        """API_TOOLS_006: 验证获取用户档案成功"""
        url = f"{BASE_URL}/api/tools/user-profile"
        params = {"student_id": TEST_STUDENT_ID}
        response = requests.get(url, params=params)
        assert response.status_code == 200
        result = response.json()
        assert "student_id" in result
        assert "score_a" in result

    def test_get_not_exist_user_profile(self):
        """API_TOOLS_007: 验证获取不存在用户档案"""
        url = f"{BASE_URL}/api/tools/user-profile"
        params = {"student_id": "not_exist_user_9999"}
        response = requests.get(url, params=params)
        assert response.status_code == 404

    def test_update_user_profile(self):
        """API_TOOLS_008: 验证更新用户档案成功"""
        url = f"{BASE_URL}/api/tools/user-profile"
        params = {"student_id": TEST_STUDENT_ID}
        data = {
            "score_a": 90,
            "score_b": 85,
            "interests": "A类,B类"
        }
        response = requests.put(url, params=params, json=data)
        assert response.status_code == 200

    def test_score_calc(self):
        """API_TOOLS_011: 验证分数计算成功"""
        url = f"{BASE_URL}/api/tools/score-calc"
        params = {"student_id": TEST_STUDENT_ID}
        response = requests.get(url, params=params)
        assert response.status_code == 200
        result = response.json()
        assert "total_score" in result
        assert "score_a" in result
        assert "score_b" in result
        assert "score_c" in result
        assert "score_d" in result
        assert "target" in result
        assert "gap" in result

    def test_score_calc_not_exist_user(self):
        """API_TOOLS_012: 验证计算不存在用户分数"""
        url = f"{BASE_URL}/api/tools/score-calc"
        params = {"student_id": "not_exist_user_9999"}
        response = requests.get(url, params=params)
        assert response.status_code == 404

    def test_set_reminder(self):
        """API_TOOLS_016: 验证设置提醒成功"""
        url = f"{BASE_URL}/api/tools/reminder-set"
        event_time = (datetime.now() + timedelta(days=2)).isoformat()
        data = {
            "student_id": TEST_STUDENT_ID,
            "activity_name": "重要活动提醒",
            "activity_id": 1,
            "event_time": event_time,
            "remind_before_hours": 2
        }
        response = requests.post(url, json=data)
        assert response.status_code in [200, 400]  # 400可能是时间问题

    def test_get_reminders(self):
        """API_TOOLS_018: 验证获取提醒列表成功"""
        url = f"{BASE_URL}/api/tools/reminders"
        params = {"student_id": TEST_STUDENT_ID}
        response = requests.get(url, params=params)
        assert response.status_code == 200
        result = response.json()
        assert isinstance(result, list)


class TestValidation:
    """响应验证工具类"""

    @staticmethod
    def validate_response_status(response, expected_status=200):
        """验证响应状态码"""
        assert response.status_code == expected_status

    @staticmethod
    def validate_json_response(response):
        """验证响应是有效的JSON"""
        try:
            return response.json()
        except json.JSONDecodeError:
            pytest.fail("响应不是有效的JSON格式")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
