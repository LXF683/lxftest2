import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

# Load env
with open('.env', 'r', encoding='utf-8') as f:
    for line in f:
        if line.startswith('SMTP_'):
            key, val = line.strip().split('=', 1)
            val = val.split('#')[0].strip()
            os.environ[key] = val

SMTP_HOST = os.environ.get('SMTP_HOST')
SMTP_PORT = int(os.environ.get('SMTP_PORT', 465))
SMTP_USER = os.environ.get('SMTP_USER')
SMTP_PASSWORD = os.environ.get('SMTP_PASSWORD')
SMTP_USE_SSL = os.environ.get('SMTP_USE_SSL', 'true').lower() == 'true'

to_email = '1125976544@qq.com'
subject = '【综测系统】测试邮件'
body = '''同学你好，

这是一条来自综测服务智能体的测试邮件。

如果你收到这封邮件，说明邮件推送功能正常运行！

——
综测服务智能体
'''

print('Sending email...')
print(f'From: {SMTP_USER}')
print(f'To: {to_email}')

try:
    msg = MIMEMultipart()
    msg["From"] = SMTP_USER
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain", "utf-8"))

    if SMTP_USE_SSL:
        server = smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=15)
    else:
        server = smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=15)
        server.starttls()

    server.login(SMTP_USER, SMTP_PASSWORD)
    server.sendmail(SMTP_USER, to_email, msg.as_string())
    server.quit()
    print('[SUCCESS] Email sent successfully!')
except Exception as e:
    print(f'[ERROR] Failed: {e}')
