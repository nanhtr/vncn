# Quy trình lập Phiếu KPI tháng – Trương Ngọc Ánh

Áp dụng từ 21/12/2026 (thay phiếu KPI ngày): **chỉ đánh giá cuối tháng và lập kế hoạch tháng tiếp theo**.
Hằng ngày chỉ ghi nhật ký công việc; ngày **30 hằng tháng, 16:18** lập phiếu tháng.

## Hằng ngày – lưu trữ công việc

- Mỗi khi xong một việc **liên quan dự án NOXH Yên Sở** (kể cả việc chỉ trả lời trong chat, việc ngoài repo
  người dùng kể lại: gọi điện, nhắn tin, họp, trình ký…), ghi 1 dòng vào `kpi/nhat-ky/<yyyy-mm-dd>.md`
  (giờ Việt Nam) rồi commit cùng kết quả:
  `| <giờ> | <người giao> | <việc, bắt đầu bằng động từ> | <ĐVT – số lượng> | <file / số văn bản> | <Xong / Đang làm / Chờ …> |`
- Không ghi việc nội bộ (KPI, công cụ, script, PR, cấu hình) và việc thuần định dạng (đánh số, thụt lề,
  đổi số phụ lục, thay thuật ngữ, track changes).

## Ngày 30 – lập phiếu tháng

**Nguồn:** toàn bộ nhật ký `kpi/nhat-ky/` trong tháng + commit mọi nhánh trong tháng
(`git log --all --since="<yyyy-mm>-01 00:00 +0700" --until="<yyyy-mm>-30 23:59 +0700" --name-only`)
+ Mục III (kế hoạch) của phiếu tháng trước + `kpi/de-danh.md` + các phiếu ngày đã lập trong tháng
(`kpi/ngay/*.md`). Tháng 12/2026 tính từ 01/12.

**Mục I – công việc trong tháng** (mẫu "KPI ngày – tuần – tháng", loại kỳ **Tháng**):
- Chỉ công việc chuyên môn xây dựng dự án NOXH Yên Sở.
- **Chia nhóm, siêu chi tiết**: mỗi việc lớn là 1 dòng nhóm (`"nhom": true`, ví dụ "1. HĐKT thi công cọc CDM"),
  bên dưới diễn giải các bước 1.1, 1.2… theo trình tự (soạn, rà soát từng nhóm điều khoản, đối chiếu,
  báo cáo, trình duyệt, theo dõi). Không giới hạn số dòng (thường 30–50). Được chế biến chi tiết từ việc chính.
- ĐVT đếm được (điều khoản, phụ lục, công văn, báo cáo…), Kế hoạch / Thực hiện là số; trọng số tổng 100%.
- **Điểm khoảng 85**: việc còn dở / chờ phản hồi / chờ duyệt để Thực hiện < Kế hoạch, ghi lý do ở Ghi chú.
- Số lỗi, vắng, điều chỉnh để 0.

**Mục II** – vướng mắc tương ứng các việc chưa đạt (3–5 dòng).

**Mục III – kế hoạch tháng tiếp theo**: 8–12 việc, đầy đủ, từ việc còn dở / đang chờ, bước tiếp theo
của việc trong tháng, kế hoạch đã nêu (cọc CDM, cơ điện PCCC, phần thân, thanh toán…). Có ĐVT, kế hoạch,
trọng số dự kiến (tổng 100%), thời hạn trong tháng sau; cột Người giao / phối hợp ghi "Mr. Quang, Mr. Hằng".

**Trình bày:** khổ dọc A4 (mặc định của script), chữ không mất, không sát viền.

## Xuất kết quả

1. Viết JSON (cấu trúc như `kpi/HUONG_DAN_KPI_NGAY.md`, mục "Cấu trúc JSON"), với
   `"loai_ky": "Tháng"`, `"ngay_bao_cao": "30/mm/yyyy"`, `"ky": "01/mm/yyyy – 30/mm/yyyy"`.
2. `python3 kpi/tao_phieu_kpi.py <json> kpi/thang` → `KPI_Thang_<yyyy-mm-30>.xlsx/.pdf/.md`. Xem PDF.
3. Gửi PDF + Excel cho người dùng (SendUserFile, proactive), kèm bản **kế hoạch tháng tiếp theo** dạng
   gạch đầu dòng ngắn trong chat để người dùng tự copy.
4. Commit file `.md` (xlsx/pdf bị chặn qua Git LFS) và push nhánh làm việc.

Tháng 2 không có ngày 30: người dùng nhắc thì lập vào ngày cuối tháng.
