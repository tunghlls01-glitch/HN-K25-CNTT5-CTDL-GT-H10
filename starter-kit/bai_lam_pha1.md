# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:** Nguyễn Anh Tùng
- **Lớp:** CNTT5
- **Link repository:** 
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_may | O(n)|  vì có dùng 1 vòng lặp để duyệt qua mảng tìm máy |
| loc_trung | O(n^2) | vì có dùng 1 vòng lặp để duyệt qua mảng thêm mã chưa có trong danh sách và bên trong append, hay còn gọi 2 vòng lặp|
| goi_het | O(n^2) | có dùng vòng lặp while mà bên trong lại có .pop(), hay còn gọi 2 vòng lặp |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X] huy_bao_hanh
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
ABBA
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

điều kiện ban đầu chỉ kiểm tra len(ma) == 1 nên với chuỗi đối xứng độ dài chẵn hoặc chuỗi rỗng, đệ quy cắt dần đến chuỗi rỗng có len(ma) == 0 rồi truy cập ma[0] gây ra IndexError
