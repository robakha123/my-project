# LMS API - Learning Management System

هذا المشروع هو نظام إدارة تعليمية (LMS) مبني باستخدام FastAPI و SQLAlchemy.

## المتطلبات المسبقة

* Python 3.8+
* PostgreSQL/MySQL
* Docker (اختياري)

## الإعداد

1.  **إنشاء بيئة افتراضية:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # لنظامي Linux/macOS
    # .venv\Scripts\activate   # لنظام Windows
    ```

2.  **تثبيت الحزم:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **تكوين قاعدة البيانات:**
    * قم بإنشاء ملف `.env` واملأ متغير `DATABASE_URL` كما هو موضح في ملف `.env.example`.

## ترحيلات قاعدة البيانات (Alembic)

1.  **إنشاء جداول قاعدة البيانات (مرة واحدة فقط):**
    ```bash
    alembic upgrade head
    ```

2.  **إنشاء ترحيل جديد (عند تعديل النماذج):**
    ```bash
    alembic revision --autogenerate -m "description_of_changes"
    ```

## تشغيل الخادم

```bash
uvicorn app.main:app --reload