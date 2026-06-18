import urllib.request
import json

url = 'http://localhost:8000/api/dify/chat'
data = {
    "query": "帮我找一下D类活动",
    "student_id": "2024001",
    "student_name": "张三",
    "grade": "大二",
    "score_a": "65",
    "score_b": "50",
    "score_c": "12",
    "score_d": "20",
    "total_score": "43.15",
    "target_score": "100",
    "intersets": "D类实践,B类竞赛"
}

req = urllib.request.Request(
    url, 
    data=json.dumps(data).encode('utf-8'),
    headers={'Content-Type': 'application/json'},
    method='POST'
)

try:
    response = urllib.request.urlopen(req, timeout=60)
    result = json.loads(response.read().decode('utf-8'))
    print('=' * 60)
    print('Dify回复内容：')
    print('=' * 60)
    print(result.get("answer", "无回答"))
    print('=' * 60)
    print(f'\n会话ID: {result.get("conversation_id", "无")}')
except urllib.error.HTTPError as e:
    print(f'HTTP错误: {e.code}')
    print(f'响应: {e.read().decode("utf-8")}')
except Exception as e:
    print(f'错误: {e}')
