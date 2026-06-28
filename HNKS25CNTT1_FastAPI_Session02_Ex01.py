"""
Sửa endpoint từ /getStudents thành /students.
Hàm get_students() trả về trực tiếp danh sách students thay vì chuyển thành chuỗi.
FastAPI sẽ tự động chuyển danh sách Python thành JSON array, 
vì vậy frontend có thể đọc và xử lý dữ liệu dễ dàng mà không cần phải chuyển đổi thêm.
"""

from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]


@app.get("/students")
def get_students():
    return students

