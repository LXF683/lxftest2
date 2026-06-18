from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # 数据库配置 - 默认使用 SQLite (本地开发)
    # 生产环境通过 .env 文件覆盖为 PostgreSQL
    DB_HOST: str = ""
    DB_PORT: int = 5432
    DB_NAME: str = "zongce"
    DB_USER: str = "teamuser"
    DB_PASSWORD: str = "Team123456"

    # 数据库 URL (优先使用，支持 sqlite 和 postgresql)
    DATABASE_URL: str = "sqlite:///./zongce.db"

    # Dify 配置
    DIFY_API_KEY: str = ""
    DIFY_BASE_URL: str = ""
    DIFY_TOKEN: str = ""  # JWT Token 认证

    # SMTP 邮件推送配置（QQ邮箱）
    SMTP_HOST: str = "smtp.qq.com"
    SMTP_PORT: int = 465
    SMTP_USE_SSL: bool = True
    SMTP_USER: str = ""          # 发件QQ邮箱，如 123456789@qq.com
    SMTP_PASSWORD: str = ""      # QQ邮箱授权码（非QQ密码），16位

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
