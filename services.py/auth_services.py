from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext

# Tạm fix cứng Secret Key ở đây để bạn test. Khi nộp bài thực tế, 
# hãy chuyển SECRET_KEY này vào file .env và load qua config nhé!
SECRET_KEY = "super_secret_key_cua_thong_khong_ai_biet" 
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Mock Database
MOCK_USERS_DB = [
    {"id": 1, "username": "admin1", "password_hash": pwd_context.hash("123456"), "role": "admin", "is_active": True},
    {"id": 2, "username": "student1", "password_hash": pwd_context.hash("123456"), "role": "user", "is_active": True},
    {"id": 3, "username": "student_banned", "password_hash": pwd_context.hash("123456"), "role": "user", "is_active": False},
]

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_user_by_username(username: str):
    for user in MOCK_USERS_DB:
        if user["username"] == username:
            return user
    return None

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt