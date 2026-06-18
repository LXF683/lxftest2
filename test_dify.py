import urllib.request
import json
import sys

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
    "intersets": "D类实践"
}

req = urllib.request.Request(
    url,
    data=json.dumps(data).encode('utf-8'),
    headers={'Content-Type': 'application/json'},
    method='POST'
)

response = urllib.request.urlopen(req, timeout=60)
result = json.loads(response.read().decode('utf-8'))

# Write to file
with open('test_output.txt', 'w', encoding='utf-8') as f:
    f.write('=' * 60 + '\n')
    f.write('Dify回复（已过滤思考过程）：\n')
    f.write('=' * 60 + '\n')
    f.write(result.get("answer", "无回答") + '\n')
    f.write('=' * 60 + '\n')

print("Done! Check test_output.txt")
