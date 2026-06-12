from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_socketio import SocketIO
from celery import Celery

db = SQLAlchemy()
jwt = JWTManager()
socketio = SocketIO(cors_allowed_origins="*")
celery = Celery()


def create_app(config_object="app.config.Config"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # 基础扩展
    db.init_app(app)
    jwt.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    socketio.init_app(app, message_queue=app.config["REDIS_URL"])

    # Celery
    celery.conf.broker_url = app.config["RABBITMQ_URL"]
    celery.conf.result_backend = app.config["REDIS_URL"]

    # 注册蓝图（各模块开发时在此注册）
    # from app.modules.user import user_bp
    # app.register_blueprint(user_bp, url_prefix="/api")

    # 健康检查
    @app.route("/api/health")
    def health():
        return {"status": "ok"}

    return app
