# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 07
- **Họ tên: Nguyễn Ngọc Khang**
- **Lớp: HCM_KS25_CNTT6**
- **Link repository: [github.com/IT301A-KS25-CTDL-GT-NguyenNgocKhang/HCM_KS25_CNTT6_CTDL-GT_H01](https://github.com/IT301A-KS25-CTDL-GT-NguyenNgocKhang/HCM_KS25_CNTT6_CTDL-GT_H01)**
- **Hệ điều hành (Windows/macOS): Windows 10**
- **Phiên bản Python (gõ `python --version`): 3.12.10**

## 4.1. Phân tích độ phức tạp

| Hàm        | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                                                                                            |
| ----------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| tim_cap_doi | O(n)                                    | Dùng vòng lặp theo độ dài n danh sách, mỗi vòng lặp tốn O(n)                                                                                                                                     |
| loc_trung   | O(n^2)                                  | Dùng vòng lặp duyệt các phần tử trong danh sách, trong điều kiện if `cap_doi["ma_don"] not in ket_qua` Cần duyệt trong mãng ket_qua để kiểm tra có mã đơn chụp trước đó chưa  |
| goi_het     | O(n)                                    | Duyệt tuần tự các cặp đôi trong danh sách và xóa ở đầu (xóa đầu tốn O(1) khấu hao )                                                                                                        |

## 4.2. Hàng cặp đôi chờ chụp

> Chấm trực tiếp trên file snapstudio/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch chụp có nút Hoàn tác

> Chấm trực tiếp trên file snapstudio/lich_chup.py.

- [ ] huy_chup
- [ ] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file snapstudio/lich_chup.py.

- [ ] hoan_tac đẩy thao tác vào _lam_lai
- [ ] lam_lai
- [ ] dat_chup, huy_chup xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file snapstudio/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)
```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)
```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
