# Mock Database cho Assignments
MOCK_ASSIGNMENTS_DB = [
    {"id": 1, "title": "Báo cáo cuối kỳ", "description": "Làm slide", "due_date": "2026-06-30", "status": "open"}
]
MOCK_SUBMISSIONS_DB = []
assignment_counter = 1
submission_counter = 0

def get_all_assignments():
    return MOCK_ASSIGNMENTS_DB

def get_assignment_by_id(assign_id: int):
    for a in MOCK_ASSIGNMENTS_DB:
        if a["id"] == assign_id:
            return a
    return None

def create_assignment(data: dict):
    global assignment_counter
    assignment_counter += 1
    new_assign = {"id": assignment_counter, "status": "open", **data}
    MOCK_ASSIGNMENTS_DB.append(new_assign)
    return new_assign

def create_submission(assign_id: int, user_id: int, file_url: str):
    global submission_counter
    submission_counter += 1
    new_sub = {
        "id": submission_counter,
        "assignment_id": assign_id,
        "user_id": user_id,
        "file_url": file_url,
        "status": "submitted"
    }
    MOCK_SUBMISSIONS_DB.append(new_sub)
    return new_sub