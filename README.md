PHẦN A: HỒ SƠ SẢN PHẨM (PRODUCT PROFILE)1. Tên sản phẩmSecure Assignment Portal (Hệ thống Quản lý Bài tập Bảo mật)2. Nỗi đau của khách hàng (Customer Pain Points)Bảo mật kém: Không kiểm soát được ai đang truy cập hệ thống, sinh viên có thể xem hoặc sửa bài tập của sinh viên khác.Khó tích hợp Frontend: Gặp lỗi CORS liên tục khi ghép nối với giao diện do chưa cấu hình chuẩn.Thiếu khả năng giám sát: Khi API chạy chậm hoặc có lỗi, hệ thống không lưu vết (log) hay định danh được request (Request ID), dẫn đến việc bảo trì rất khó khăn.3. Nhóm người dùng & Vai trò (Roles)Admin (Giảng viên/Quản trị viên): Quản lý toàn bộ tài nguyên bài tập (Tạo, Sửa, Xóa).User (Sinh viên/Học viên): Chỉ có thể xem danh sách bài tập chung, nộp bài tập của chính mình và xem điểm bài nộp của mình.4. Quy tắc nghiệp vụ (Business Rules)Tài khoản bị khóa (is_active = False) sẽ bị chặn ngay tại bước kiểm tra token.Admin có toàn quyền thao tác trên Assignments.User chỉ có thể nộp bài và xem lịch sử nộp bài do chính mình tạo ra (Kiểm tra quyền sở hữu dữ liệu - Data Ownership).5. Danh sách API & Phân tích Input/OutputMethodEndpointRoleChức năngInput (Body/Params)Output (JSON)POST/api/auth/loginBất kỳĐăng nhập, cấp JWT{username, password}{access_token, token_type}GET/api/users/meAdmin, UserLấy thông tin cá nhânJWT Token{id, username, role, is_active}POST/api/assignments/AdminTạo bài tập mới{title, description, due_date}{id, title, status}PUT/api/assignments/{id}AdminCập nhật bài tập{title, description, due_date}{id, title, ...} (updated)DELETE/api/assignments/{id}AdminXóa bài tậpPath: id{message: "Deleted successfully"}GET/api/assignments/Admin, UserXem danh sách bài tậpLọc theo status[{id, title, due_date}]POST/api/assignments/{id}/submitUserNộp bài tập (của mình)Path: id, Body: {file_url}{submission_id, user_id, status}6. Sơ đồ luồng & Kiến trúc (Architecture Flow)Quá trình xử lý một request yêu cầu bảo mật (ví dụ: Nộp bài tập) sẽ đi qua các lớp sau:PlaintextFrontend Yêu cầu nộp bài (kèm JWT)
       ↓
[CORS Middleware] (Cho phép origin hợp lệ, không chặn OPTIONS)
       ↓
[Custom Middleware] (Sinh Request ID, Bắt đầu tính giờ, Log method/URL)
       ↓
[Router] (Nhận yêu cầu POST /assignments/{id}/submit)
       ↓
[Authentication Dependency] (Giải mã JWT -> Bắt lỗi hết hạn/sai chữ ký -> Kiểm tra User tồn tại & is_active)
       ↓
[Authorization/Role Dependency] (Kiểm tra xem User có quyền User không)
       ↓
[Service/Controller] (Kiểm tra quyền sở hữu: Bài nộp này có đúng của user đang request không?)
       ↓
[Data Store] (Lưu dữ liệu submission)
       ↓
[Custom Middleware] (Kết thúc tính giờ, Log status code, Thêm Request-ID vào Header)
       ↓
Trả Response về Frontend