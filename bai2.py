# Phần 1. Phân tích lỗi
#   1. Endpoint hiện tại đang được khai báo là GET /student
#   2. Gọi GET /students bị lỗi do đang khai báo GET /student 
#   3. Endpoint dùng để đại diện cho một tập hợp/danh sách tài nguyên (collection) nên sử dụng
#      danh từ số nhiều (ở đây là /students). Việc để /student vừa sai yêu cầu khách hàng, vừa
#      dễ gây nhầm lẫn với API lấy chi tiết một sinh viên. 
#   4. Dòng return students[0] chỉ lấy và trả về phần tử đầu tiên trong danh sách (sinh viên ở
#      vị trí index 0). Yêu cầu nghiệp vụ của khách hàng là phải trả về toàn bộ danh sách sinh viên. 
#   5. Đường dẫn đúng phải là: GET /students

# Sửa lỗi 
from fastapi import FastAPI
app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A", "age": 20},
    {"id": 2, "name": "Tran Thi B", "age": 21},
    {"id": 3, "name": "Le Van C", "age": 22}
]

@app.get("/students")
def get_all_students():
    return students