# app/main.py
from fastapi import FastAPI
from .routers import user_router # استيراد راوترات المستخدمين

app = FastAPI(title="LMS API")

# تضمين الراوترات
app.include_router(user_router.router)
# ... أضف هنا باقي الراوترات (courses, enrollments, assignments, submissions) ...

@app.get("/")
def read_root():
    return {"message": "Welcome to the LMS API"}