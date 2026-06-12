import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-secret-key")

    # MySQL
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://root:root123@localhost:3306/second_hand_trade",
    )

    # Redis
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

    # Elasticsearch
    ES_HOST = os.getenv("ES_HOST", "http://localhost:9200")

    # RabbitMQ
    RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://guest:guest@localhost:5672/%2F")

    # OSS
    OSS_ACCESS_KEY = os.getenv("OSS_ACCESS_KEY", "")
    OSS_SECRET_KEY = os.getenv("OSS_SECRET_KEY", "")
    OSS_BUCKET = os.getenv("OSS_BUCKET", "second-hand-trade")
    OSS_ENDPOINT = os.getenv("OSS_ENDPOINT", "")

    # Baidu OCR
    BAIDU_OCR_APP_ID = os.getenv("BAIDU_OCR_APP_ID", "")
    BAIDU_OCR_API_KEY = os.getenv("BAIDU_OCR_API_KEY", "")
    BAIDU_OCR_SECRET_KEY = os.getenv("BAIDU_OCR_SECRET_KEY", "")

    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
