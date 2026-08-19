from fastapi import APIRouter, Depends, HTTPException, status
from dependencies.authorization import require_admin, require_user
from dependencies.authentication import get_current_user

router = APIRouter()

# ----------------------------------------------------
# 3 ENDPOINTS CHỈ DÀNH CHO ADMIN
# ----------------------------------------------------
@router.post("/", dependencies=[Depends(require_admin)])
async def create_assignment(data: dict):
    # Logic tạo bài tập
    return {"message": "Tạo bài tập thành công"}

@router.put("/{id}", dependencies=[Depends(require_admin)])
async def update_assignment(id: int, data: dict):
    return {"message": f"Cập nhật bài tập {id} thành công"}

@router.delete("/{id}", dependencies=[Depends(require_admin)])
async def delete_assignment(id: int):
    return {"message": f"Xóa bài tập {id} thành công"}

# ----------------------------------------------------
# ENDPOINT USER CẦN KIỂM TRA QUYỀN SỞ HỮU (DATA OWNERSHIP)
# ----------------------------------------------------
@router.post("/{id}/submit")
async def submit_assignment(id: int, data: dict, current_user: dict = Depends(require_user)):
    # Ràng buộc: User chỉ được nộp bài với thông tin định danh của chính mình.
    # Ngăn chặn tình trạng user A gửi request nộp bài thay cho user B.
    
    student_id_in_request = data.get("student_id")
    
    if student_id_in_request != current_user.get("id"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bạn không thể nộp bài tập thay cho người khác"
        )
        
    return {"message": "Nộp bài thành công", "user_id": current_user["id"]}