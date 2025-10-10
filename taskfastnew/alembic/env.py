import os
import sys
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool

# 👇 التعديلات الضرورية تبدأ من هنا 👇
# --------------------------------------------------------------------------

# 1. إضافة مسار جذر المشروع للسماح باستيراد 'app'
# هذا يحل مشكلة ModuleNotFoundError عند تشغيل Alembic
# (تأكد أن هذا الأمر يُنفذ من داخل مجلد 'fastapi-lms')
sys.path.append(os.getcwd())

# 2. استيراد Base ونماذج المشروع من app/database و app/
# يجب أن يكون المسار صحيحاً بناءً على هيكلة ملفاتك
from app.database import Base # نستورد Base لتعريف target_metadata
from app import models # نستورد models لضمان التعرف على جميع الجداول

# 3. استيراد dotenv لقراءة سلسلة الاتصال من ملف .env
from dotenv import load_dotenv

# --------------------------------------------------------------------------
# 👆 التعديلات الضرورية تنتهي هنا 👆

from alembic import context

# هذا هو إعداد التكوين من alembic.ini
config = context.config

# إعداد logging (لا يجب تعديله)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 4. قراءة متغير البيئة DATABASE_URL من ملف .env
# هذا يضمن أن Alembic يستخدم نفس إعدادات قاعدة البيانات الخاصة بـ FastAPI
load_dotenv()
config.set_main_option('sqlalchemy.url', os.getenv('DATABASE_URL'))


# 5. تعيين target_metadata لنماذج SQLAlchemy
# هذا يخبر Alembic بالجداول التي يجب أن يديرها
target_metadata = Base.metadata

# ... (بقية الدالة run_migrations_offline و run_migrations_online لا تُعدل) ...
# ... (نهاية الملف) ...

def run_migrations_offline() -> None:
    # ... (الكود الأصلي هنا) ...
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    # ... (الكود الأصلي هنا) ...
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()