from fastapi import Depends, HTTPException, status
from dependencies.authentication import get_current_user

class RoleChecker:
    def __init__(self, allowed_roles: list):
        self.allowed_roles = allowed_roles

    def __call__(self, current_user: dict = Depends(get_current_user)):
        if current_user.get("role") not in self.allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Bạn không có quyền thực hiện thao tác này"
            )
        return current_user

# Tạo sẵn các dependencies để dùng trong Router
require_admin = RoleChecker(["admin"])
require_user = RoleChecker(["user", "admin"])