# Lộ Trình Học Công Nghệ Thông Tin (IT) & Code Cơ Bản

Tài liệu này tổng hợp phương pháp học hiệu quả cho người mới bắt đầu ngành Công nghệ Thông tin (IT) cùng các ví dụ code nền tảng dễ hiểu.

---

## 1. Cách Học Ngành Công Nghệ Thông Tin Hiệu Quả

### Tư duy cốt lõi
* **Hiểu bản chất thay vì học vẹt cú pháp:** Khi nắm rõ cách biến, vòng lặp, điều kiện, bộ nhớ và luồng xử lý hoạt động, bạn có thể chuyển sang bất kỳ ngôn ngữ nào nhanh hơn.
* **Code tay mỗi ngày:** Đọc lý thuyết hoặc xem video chỉ giúp nhận mặt khái niệm. Tự gõ lại code, cố tình tạo lỗi và tự sửa lỗi (debug) mới giúp nhớ lâu.
* **Chia nhỏ bài toán:** Trước khi viết code, hãy chia bài toán lớn thành các bước nhỏ rõ ràng (Input → Xử lý → Output).

### Lộ trình nền tảng gợi ý
1. **Tư duy lập trình & Ngôn ngữ đầu tiên:** Biến, kiểu dữ liệu, toán tử, câu lệnh điều kiện (`if`/`else`), vòng lặp (`while`/`for`), danh sách/mảng, hàm.
2. **Kiến trúc máy tính & Hệ điều hành:** Cách CPU, RAM, bộ nhớ lưu trữ và hệ điều hành phối hợp khi chạy chương trình.
3. **Cấu trúc dữ liệu & Giải thuật:** Mảng, danh sách liên kết, ngăn xếp, hàng đợi, tìm kiếm, sắp xếp và độ phức tạp thời gian.
4. **Cơ sở dữ liệu & Mạng máy tính:** Lưu trữ, truy vấn dữ liệu (SQL) và cách các thiết bị trao đổi dữ liệu qua mạng/Internet.
5. **Làm dự án nhỏ & Dùng Git:** Tạo công cụ console, trang web đơn giản hoặc bài tập thực tế và lưu phiên bản bằng Git/GitHub.

### Thói quen học tập tốt
* **Ghi chú ngắn gọn:** Tự tóm tắt lại kiến thức sau mỗi buổi học bằng ngôn ngữ của chính bạn.
* **Đọc thông báo lỗi:** Đừng vội xóa code khi gặp lỗi; hãy đọc dòng báo lỗi để biết sai ở đâu và vì sao.
* **Làm dự án vừa sức:** Bắt đầu từ các bài toán nhỏ như quản lý danh sách, máy tính mini, kiểm tra dữ liệu rồi mới nâng cấp dần.

---

## 2. Các Ví Dụ Code Cơ Bản

### Ví dụ 1: Biến, điều kiện và vòng lặp `while` (Python)
Chương trình nhập điểm số và kiểm tra xếp loại, cho phép nhập lại nếu điểm không hợp lệ:

```python
tiep_tuc = "y"

while tiep_tuc == "y":
    diem = float(input("Nhap diem (0 - 10): "))

    if diem < 0 or diem > 10:
        print("Diem khong hop le. Vui long nhap tu 0 den 10.")
    elif diem >= 8.0:
        print("Xep loai: Gioi")
    elif diem >= 6.5:
        print("Xep loai: Kha")
    elif diem >= 5.0:
        print("Xep loai: Trung binh")
    else:
        print("Xep loai: Yeu")

    tiep_tuc = input("Ban co muon nhap tiep khong? (y/n): ")
