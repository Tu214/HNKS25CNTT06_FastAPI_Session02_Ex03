from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

"""
PHẦN 1: BÁO CÁO PHÂN TÍCH
1. Input: Danh sách `students` chứa thông tin sinh viên (id, name, status).
2. Output: JSON Object chứa cấu trúc gồm `message` và mảng `data` lưu danh sách 
   các sinh viên thỏa mãn điều kiện lọc.
3. Điều kiện xác định sinh viên đang học: `status == "active"`.
4. Các bước xử lý API:
   - Bước 1: Tiếp nhận request gửi tới endpoint `GET /students/active`.
   - Bước 2: Duyệt qua mảng `students`, lọc ra các phần tử có `status` là "active".
   - Bước 3: Kiểm tra độ dài danh sách sau khi lọc.
     + Nếu rỗng (len == 0): Trả về thông báo "Không có sinh viên đang học" kèm data [].
     + Nếu có dữ liệu: Trả về thông báo "Danh sách sinh viên đang học" kèm data tương ứng.
"""

# PHẦN 2: TRIỂN KHAI CODE
@app.get("/students/active")
def get_active_students():
    active_list = [student for student in students if student["status"] == "active"]
    
    # Xử lý ràng buộc khi không tìm thấy sinh viên nào đang học
    if not active_list:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    # Trả về kết quả mong đợi khi có dữ liệu thỏa mãn
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_list
    }