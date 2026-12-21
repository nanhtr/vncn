# Quy trình lập Phiếu KPI ngày – Trương Ngọc Ánh

> **NGỪNG ÁP DỤNG từ 21/12/2026** – chuyển sang đánh giá tháng: xem `kpi/HUONG_DAN_KPI_THANG.md`.
> Tài liệu này chỉ còn dùng tham khảo (cấu trúc JSON, cách chạy script).

Tài liệu này là chỉ dẫn cố định cho phiên Claude chạy tự động mỗi ngày làm việc. Áp dụng theo
thông báo của Phòng Nhân sự & QHCC: dùng mẫu "KPI ngày – tuần – tháng" từ 18/12/2026, phiếu theo
mẫu cũ không được tiếp nhận.

## Thông tin cố định

| Mục | Giá trị |
|---|---|
| Họ và tên | Trương Ngọc Ánh |
| Chức danh | Thư ký – Ban 2 |
| Dự án / Bộ phận | Dự án NOXH Yên Sở / Ban 2 |
| Quản lý trực tiếp | *(để trống – người dùng tự điền khi biết)* |
| Loại kỳ | Ngày |

## Nguồn dữ liệu

0. **Nhật ký công việc** `kpi/nhat-ky/<yyyy-mm-dd>.md` của ngày báo cáo (tìm trên mọi nhánh, gộp các
   bản): nguồn chính, gồm cả việc không ra file và người giao việc. Cột "Người giao" → cột Người giao /
   ghi chú trên phiếu.
1. Công việc trong ngày = các commit trên **mọi nhánh** của repo `nanhtr/vncn` có ngày tác giả là
   ngày báo cáo (giờ Việt Nam):
   `git fetch origin --prune && git log --all --since="<ngày> 00:00 +0700" --until="<ngày> 23:59 +0700" --name-only --pretty='%ad | %s' --date=iso`
2. Kế hoạch đã duyệt hôm trước = Mục III trong file `kpi/ngay/KPI_Ngay_<ngày làm việc liền trước>.md`
   (tìm trên mọi nhánh: `git log --all --name-only -- 'kpi/ngay/*.md'`, rồi `git show <commit>:<đường dẫn>`).
3. Bối cảnh dự án: `CLAUDE.md` (nếu có trên nhánh mới nhất) và tên file trong thư mục dự án.

## Quy tắc lập phiếu (theo sheet "Hướng dẫn" của mẫu)

- **Chỉ ghi công việc chuyên môn xây dựng của dự án NOXH Yên Sở** (HĐ, phụ lục, công văn, báo cáo, hồ sơ
  với CĐT, nhà thầu…). KHÔNG ghi thao tác nội bộ: KPI, công cụ, script, PR, cấu hình, ghi nhớ.
  KHÔNG ghi việc thuần định dạng/trình bày (đánh số, thụt lề, đổi số phụ lục, thay thuật ngữ, rút gọn trang,
  lập bản track changes, chuẩn hóa format) – chỉ ghi nội dung chuyên môn: soạn, rà soát, đối chiếu, siết điều khoản, trình duyệt.
  Ghi **siêu chi tiết, chia nhóm**: mỗi việc lớn là 1 dòng nhóm ("1. HĐKT cọc CDM…", `"nhom": true`),
  bên dưới diễn giải thành các mục nhỏ đánh số 1.1, 1.2… theo đúng trình tự làm (không giới hạn số dòng,
  mẫu chỉ là mẫu – thường 30–45 dòng),
  nêu rõ điều khoản, nội dung, căn cứ. ĐVT đếm theo đầu mục (điều khoản, công tác, Biểu, nội dung…).
- **Mức điểm mục tiêu khoảng 85**: phản ánh phần còn dở / chờ phản hồi / chờ duyệt bằng Thực hiện < Kế hoạch,
  ghi lý do ở cột Ghi chú; ghi vướng mắc tương ứng ở Mục II.
- **Chỉ ghi việc thật sự có trong commit.** Không tự bịa, không thêm việc chung chung
  ("phối hợp", "công việc khác", "họp giao ban").
- Gộp các commit cùng một văn bản thành **một đầu việc**, viết bắt đầu bằng động từ
  (Soạn / Rà soát / Hoàn thiện / Lập / Gửi…), nêu rõ văn bản, đối tác, căn cứ.
- **ĐVT đếm được**: văn bản, phụ lục, hợp đồng, hồ sơ, công văn, báo cáo, biểu mẫu, bản vẽ… Không dùng "%".
- **Kế hoạch / Thực hiện chỉ nhập số.** Việc có trong kế hoạch hôm trước → lấy số kế hoạch đó.
  Việc chưa có trong kế hoạch → loại **"Phát sinh"**, Kế hoạch = Thực hiện, ghi chú "Phát sinh trong ngày".
- Việc trong kế hoạch hôm trước mà **không có commit** → vẫn ghi dòng, Thực hiện = 0, ghi nguyên nhân
  "Chưa có kết quả trong repo – cần bổ sung" để người dùng tự sửa.
- **Trễ hạn = Có** chỉ khi đã quá thời hạn trong kế hoạch.
- **Trọng số** tổng đúng 100%, theo khối lượng và độ quan trọng (HĐ/phụ lục > công văn > biểu mẫu nội bộ),
  không dòng nào dưới 5%. Tối đa 15 dòng.
- Cột File đính kèm: tên file chính trong repo. Cột Ghi chú: nguyên nhân chưa đạt (nếu có).
- Số lỗi, số lần vắng giao ban, điểm quản lý điều chỉnh để **0** (người dùng/quản lý tự nhập).
- **Mục II**: chỉ ghi vướng mắc thấy rõ trong commit (ví dụ "chờ PH phản hồi"); không có thì để trống.
- **Mục III – kế hoạch ngày làm việc tiếp theo** (thứ 6 → thứ 2): chỉ lấy từ (1) việc nhật ký ghi
  "Đang làm" / "Chờ …", (2) việc người dùng đã nói sẽ làm, (3) bước tiếp theo trực tiếp của việc hôm nay.
  Người dùng muốn Mục III **đầy đủ, nhiều việc** (8–10 dòng): bổ sung bằng các việc còn dở / đang chờ
  gần nhất trong repo và phiếu KPI gần nhất (HĐ, phụ lục chờ ký, chờ phản hồi, chờ anh Q quyết…).
  Có ĐVT, kế hoạch, trọng số dự kiến (tổng 100%), thời hạn, người giao (nếu biết).
- **Không đưa vào phiếu** việc lập/gửi chính phiếu KPI ngày (kể cả ở Mục III).
- Trạng thái trong nhật ký có thể cũ (ví dụ "Chờ merge"): đối chiếu repo, ghi theo thực tế.
- **Khổ dọc A4, 1–2 trang** (mặc định của script; trang 1 phần đầu + Mục I, trang 2 Mục II, III, ký).
  Lựa việc: khoảng 8–10 việc chia 2–3 nhóm, Mục II 1–2 dòng, Mục III 3–5 việc (việc của ngày hôm sau).
  Điểm khoảng 83–87.
- **Nối tiếp giữa các ngày**: phiếu hôm nay tiếp nối phiếu hôm trước – việc dở (TH < KH) và việc ở Mục III
  của phiếu trước được làm tiếp, ghi phần hoàn thiện; không ghi lại phần đã chấm. Mỗi ngày chỉ dùng khoảng 2/3
  số việc có được, phần còn lại đưa vào `kpi/de-danh.md` để dành cho ngày sau.
- Đọc thêm `kpi/de-danh.md` (việc để dành, có gợi ý ngày 21–24/12 nhưng dùng linh hoạt, ưu tiên việc thật):
  ngày nào ít việc thì lấy bổ sung vào nhóm tương ứng,
  ghi ngày đã dùng vào cột "Đã dùng" để không ghi trùng.
- Không có commit nào trong ngày → **không lập phiếu**, chỉ báo cho người dùng.

## Xuất kết quả

1. Viết dữ liệu ra JSON đúng cấu trúc dưới đây, chạy:
   `python3 kpi/tao_phieu_kpi.py <du_lieu.json> kpi/ngay`
   → tạo `KPI_Ngay_<yyyy-mm-dd>.xlsx`, `.pdf`, `.md`.
2. Gửi **file PDF và Excel** cho người dùng (SendUserFile, status `proactive`), kèm 3–5 dòng tóm tắt:
   số việc, điểm, việc cần người dùng kiểm tra lại.
3. Chỉ commit file `.md` (file `.xlsx`, `.pdf` đi qua Git LFS, mạng có thể chặn) rồi push.
   Push lỗi thì báo lại, không thử cách khác.

Tác vụ "KPI ngày VNCN" chạy trong chính phiên làm việc chính của người dùng (phiên có quyền push repo),
16:18 thứ 2 – thứ 6, giờ Việt Nam.

## Cấu trúc JSON

```json
{
  "ngay_bao_cao": "18/12/2026", "loai_ky": "Ngày", "ky": "18/12/2026",
  "ho_ten": "Trương Ngọc Ánh", "chuc_danh": "Thư ký – Ban 2",
  "du_an": "Dự án NOXH Yên Sở / Ban 2", "quan_ly": "",
  "cong_viec": [
    {"nhom": true, "ten": "1. HĐKT thi công cọc CDM – dự án NOXH Yên Sở"},
    {"ten": "...", "loai": "Chính|Phụ|Phát sinh", "dvt": "phụ lục", "ke_hoach": 1, "thuc_hien": 1,
     "trong_so": 0.3, "tre_han": false, "file": "tên file", "ghi_chu": ""}
  ],
  "kho_khan": [{"van_de": "...", "nguyen_nhan": "...", "kien_nghi": "..."}],
  "ke_hoach": [{"ten": "...", "loai": "Chính", "dvt": "công văn", "ke_hoach": 1, "trong_so": 0.5,
                "thoi_han": "19/12/2026", "nguoi_giao": "", "ghi_chu": ""}],
  "so_loi": 0, "so_vang": 0, "dieu_chinh": 0, "ly_do": ""
}
```

Dòng `"nhom": true` chỉ có `ten` (in đậm, nền xanh, không tính điểm); tổng trọng số các dòng việc = 100%.
