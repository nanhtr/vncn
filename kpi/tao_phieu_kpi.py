#!/usr/bin/env python3
"""Điền Phiếu KPI cá nhân (mẫu VNCN E&C áp dụng từ 18/12/2026) từ một file JSON.

Cách dùng:
    python3 kpi/tao_phieu_kpi.py <du_lieu.json> <thu_muc_xuat>

Kết quả: <thu_muc_xuat>/KPI_<loai>_<ngay>.xlsx, .pdf (nếu có LibreOffice) và .md.
Cấu trúc JSON xem kpi/HUONG_DAN_KPI_NGAY.md.
"""
import base64, io, json, os, subprocess, sys
from datetime import datetime
from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
MAU = os.path.join(HERE, "mau", "MAU_KPI_NGAY_TUAN_THANG.xlsx.b64")
DONG_CV = range(19, 34)      # 15 dòng Mục I
DONG_KK = range(38, 43)      # 5 dòng Mục II
DONG_KH = range(45, 55)      # 10 dòng Mục III


def main(src, out_dir):
    d = json.load(open(src, encoding="utf-8"))
    cv, kk, kh = d.get("cong_viec", []), d.get("kho_khan", []), d.get("ke_hoach", [])
    if not cv:
        sys.exit("Không có công việc nào ở Mục I.")
    if len(cv) > 15 or len(kk) > 5 or len(kh) > 10:
        sys.exit("Vượt số dòng của mẫu: Mục I tối đa 15, Mục II tối đa 5, Mục III tối đa 10.")
    tong = round(sum(x["trong_so"] for x in cv), 4)
    if tong != 1:
        sys.exit(f"Tổng trọng số Mục I = {tong:.2%}, phải đúng 100%.")

    import warnings; warnings.filterwarnings("ignore")
    wb = load_workbook(io.BytesIO(base64.b64decode(open(MAU).read())))
    ws = wb["PHIẾU KPI CÁ NHÂN"]

    ws["C4"] = d["ngay_bao_cao"]; ws["G4"] = d.get("loai_ky", "Ngày")
    ws["C5"] = d["ho_ten"]; ws["G5"] = d.get("du_an", "")
    ws["C6"] = d.get("chuc_danh", ""); ws["G6"] = d.get("quan_ly", "")
    ws["C7"] = d.get("ky", d["ngay_bao_cao"])
    ws["C11"] = d.get("so_loi", 0); ws["C12"] = d.get("so_vang", 0)
    ws["C14"] = d.get("dieu_chinh", 0); ws["D14"] = d.get("ly_do", "")

    # Xoá dữ liệu mẫu, giữ công thức H, I
    for r in DONG_CV:
        for col in "BCDEFGJKL":
            ws[f"{col}{r}"] = None
    for i, x in enumerate(cv):
        r = DONG_CV[i]
        ws[f"B{r}"] = x["ten"]; ws[f"C{r}"] = x.get("loai", "Chính"); ws[f"D{r}"] = x["dvt"]
        ws[f"E{r}"] = x["ke_hoach"]; ws[f"F{r}"] = x["thuc_hien"]; ws[f"G{r}"] = x["trong_so"]
        ws[f"J{r}"] = "Có" if x.get("tre_han") else None
        ws[f"K{r}"] = x.get("file", ""); ws[f"L{r}"] = x.get("ghi_chu", "")
        ws.row_dimensions[r].height = max(54.75, 14 * (-(-len(x["ten"]) // 50)) + 6)
    for i, x in enumerate(kk):
        r = DONG_KK[i]
        ws[f"B{r}"] = x.get("van_de", ""); ws[f"D{r}"] = x.get("nguyen_nhan", ""); ws[f"J{r}"] = x.get("kien_nghi", "")
    for i, x in enumerate(kh):
        r = DONG_KH[i]
        ws[f"B{r}"] = x["ten"]; ws[f"C{r}"] = x.get("loai", "Chính"); ws[f"D{r}"] = x["dvt"]
        ws[f"E{r}"] = x["ke_hoach"]; ws[f"F{r}"] = x.get("trong_so")
        ws[f"G{r}"] = x.get("thoi_han", ""); ws[f"I{r}"] = x.get("nguoi_giao", ""); ws[f"K{r}"] = x.get("ghi_chu", "")
        ws.row_dimensions[r].height = max(30, 14 * (-(-len(x["ten"]) // 55)) + 4)
    ws["D57"] = "NGƯỜI LẬP BÁO CÁO"
    ws["D61"] = d["ho_ten"]
    from openpyxl.styles import Font
    ws["D61"].font = Font(name="Times New Roman", size=11, bold=True)

    # openpyxl làm rơi danh sách thả xuống cột "Loại" (tham chiếu sheet khác) → thêm lại
    dv = DataValidation(type="list", formula1='"Chính,Phụ,Phát sinh"', allow_blank=True)
    dv.add("C19:C33"); dv.add("C45:C54"); ws.add_data_validation(dv)

    os.makedirs(out_dir, exist_ok=True)
    ngay = datetime.strptime(d["ngay_bao_cao"], "%d/%m/%Y").strftime("%Y-%m-%d")
    base = os.path.join(out_dir, f"KPI_{d.get('loai_ky', 'Ngày').replace('à', 'a')}_{ngay}")
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(base + ".xlsx")
    # PDF chỉ in sheet phiếu cá nhân
    tmp = os.path.join(out_dir, ".in_phieu")
    os.makedirs(tmp, exist_ok=True)
    wb2 = load_workbook(base + ".xlsx")
    for name in wb2.sheetnames:
        if name != ws.title:
            del wb2[name]
    wb2.save(os.path.join(tmp, os.path.basename(base) + ".xlsx"))
    try:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", out_dir,
                        os.path.join(tmp, os.path.basename(base) + ".xlsx")],
                       check=True, capture_output=True, timeout=180)
    except Exception as e:
        print("Không xuất được PDF:", e)
    finally:
        import shutil; shutil.rmtree(tmp, ignore_errors=True)

    # Bản tóm tắt dạng chữ (đọc được trên GitHub, làm căn cứ cho kỳ sau)
    diem = sum(x["trong_so"] * min(x["thuc_hien"] / x["ke_hoach"], 1) * 100 for x in cv if x["ke_hoach"])
    tru = 2 * sum(1 for x in cv if x.get("tre_han")) + 5 * d.get("so_loi", 0) + 2 * d.get("so_vang", 0)
    ct = max(0, min(100, diem - tru))
    chinh = max(0, min(100, ct + max(-5, min(5, d.get("dieu_chinh", 0)))))
    xl = next(k for m, k in [(95, "AA"), (80, "A"), (70, "B"), (50, "C"), (0, "D")] if chinh >= m)
    L = [f"# KPI {d.get('loai_ky', 'Ngày').lower()} {d['ngay_bao_cao']} – {d['ho_ten']}", "",
         f"Điểm hoàn thành {diem:.2f} · trừ {tru} · điều chỉnh {d.get('dieu_chinh', 0)} → **{chinh:.2f} ({xl})**", "",
         "## I. Công việc đã thực hiện", "",
         "| # | Công việc | Loại | ĐVT | KH | TH | Trọng số | Trễ hạn | Bằng chứng / ghi chú |", "|---|---|---|---|---|---|---|---|---|"]
    for i, x in enumerate(cv, 1):
        L.append(f"| {i} | {x['ten']} | {x.get('loai','Chính')} | {x['dvt']} | {x['ke_hoach']} | {x['thuc_hien']} | "
                 f"{x['trong_so']:.0%} | {'Có' if x.get('tre_han') else ''} | {x.get('file','')} {x.get('ghi_chu','')} |")
    if kk:
        L += ["", "## II. Khó khăn, vướng mắc", "", "| Vướng mắc | Nguyên nhân | Kiến nghị |", "|---|---|---|"]
        L += [f"| {x.get('van_de','')} | {x.get('nguyen_nhan','')} | {x.get('kien_nghi','')} |" for x in kk]
    L += ["", "## III. Kế hoạch kỳ tiếp theo", "",
          "| # | Công việc | Loại | ĐVT | KH | Trọng số | Thời hạn | Người giao / phối hợp |", "|---|---|---|---|---|---|---|---|"]
    for i, x in enumerate(kh, 1):
        ts = f"{x['trong_so']:.0%}" if x.get("trong_so") is not None else ""
        L.append(f"| {i} | {x['ten']} | {x.get('loai','Chính')} | {x['dvt']} | {x['ke_hoach']} | {ts} | "
                 f"{x.get('thoi_han','')} | {x.get('nguoi_giao','')} |")
    open(base + ".md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"Xong: {base}.xlsx / .pdf / .md – điểm {chinh:.2f} ({xl})")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
