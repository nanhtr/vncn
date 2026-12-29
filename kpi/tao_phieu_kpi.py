#!/usr/bin/env python3
"""Điền Phiếu KPI cá nhân (mẫu VNCN E&C áp dụng từ 18/12/2026) từ một file JSON.

Cách dùng:
    python3 kpi/tao_phieu_kpi.py <du_lieu.json> <thu_muc_xuat>

Kết quả: <thu_muc_xuat>/KPI_<loai>_<ngay>.xlsx, .pdf (nếu có LibreOffice) và .md.
Mục I, II, III không giới hạn số dòng: phần từ dòng 19 trở xuống được dựng lại theo
kiểu dáng của mẫu, công thức tính điểm giữ nguyên. Dòng có "nhom": true là dòng nhóm
(đầu mục lớn, không chấm điểm). Cấu trúc JSON xem kpi/HUONG_DAN_KPI_NGAY.md.
"""
import base64, copy, re, io, json, os, shutil, subprocess, sys, warnings
from datetime import datetime
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
MAU = os.path.join(HERE, "mau", "MAU_KPI_NGAY_TUAN_THANG.xlsx.b64")
COLS = "ABCDEFGHIJKL"
NHOM_FILL = PatternFill("solid", fgColor="E8F0FB")
TNR = "Times New Roman"


def lines(text, width):
    """Số dòng ước tính khi xuống dòng theo từ trong ô rộng `width` ký tự."""
    n = 0
    for para in str(text or "").split("\n"):
        cur = 0
        n += 1
        for w in para.split():
            if cur and cur + 1 + len(w) > width:
                n += 1
                cur = len(w)
            else:
                cur += (1 if cur else 0) + len(w)
    return max(1, n)


LH, PAD = 18, 10  # chiều cao 1 dòng chữ 14pt và phần đệm trên/dưới (pt)


def cao(*pairs, toi_thieu=30):
    if GON:
        toi_thieu = min(toi_thieu, 22)
    return max(toi_thieu, LH * max(lines(t, w) for t, w in pairs) + PAD)


GON = False  # bản gọn: dòng thấp hơn
DOC = True   # khổ dọc (mặc định); JSON "kho": "ngang" để in khổ ngang
# số ký tự trên 1 dòng của từng ô (khổ ngang, khổ dọc)
CW_NGANG = dict(nhom=150, ten=52, ghi_chu=30, file=20, dvt=13, kk1=62, kk2=62, kk3=54, kh=52, kh_gc=50, kh_ng=18, hop=50)
CW_DOC = dict(nhom=150, ten=43, ghi_chu=14, file=12, dvt=9, kk1=50, kk2=48, kk3=40, kh=42, kh_gc=32, kh_ng=12, hop=42)
CW = CW_NGANG
RONG_DOC = dict(A=2, B=41, C=8, D=10, E=7, F=7, G=7, H=8, I=7, J=6, K=14, L=17)


def main(src, out_dir):
    d = json.load(open(src, encoding="utf-8"))
    global LH, PAD, GON, DOC, CW
    DOC = d.get("kho", "doc") != "ngang"
    if DOC:
        LH, PAD, GON, CW = 14.5, 4, True, CW_DOC
    elif d.get("mot_trang"):
        LH, PAD, GON = 17, 5, True
    cv, kk, kh = d.get("cong_viec", []), d.get("kho_khan", []), d.get("ke_hoach", [])
    viec = [x for x in cv if not x.get("nhom")]
    if not viec:
        sys.exit("Không có công việc nào ở Mục I.")
    tong = round(sum(x["trong_so"] for x in viec), 4)
    if tong != 1:
        sys.exit(f"Tổng trọng số Mục I = {tong:.2%}, phải đúng 100%.")

    warnings.filterwarnings("ignore")
    wb = load_workbook(io.BytesIO(base64.b64decode(open(MAU).read())))
    ws = wb["PHIẾU KPI CÁ NHÂN"]

    # ---- Phần đầu phiếu (dòng 1–18 giữ nguyên mẫu)
    for c, w in (RONG_DOC if DOC else dict(B=60, D=18, K=30, L=36)).items():
        ws.column_dimensions[c].width = w
    nhan = copy.copy(ws["F4"]._style)
    gt = copy.copy(ws["C5"]._style)
    for r, (lab, val) in zip(range(4, 8), [("Loại kỳ:", d.get("loai_ky", "Ngày")),
                                            ("Dự án / Bộ phận:", d.get("du_an", "")),
                                            ("Quản lý trực tiếp:", d.get("quan_ly", "")), (None, None)]):
        for c in "FGHIJKL":
            ws[f"{c}{r}"].value = None
        if lab:
            ws[f"E{r}"].value = None
            ws[f"E{r}"]._style = copy.copy(nhan); ws[f"E{r}"] = lab
            ws.merge_cells(f"E{r}:G{r}")
            for c in "HIJKL":
                ws[f"{c}{r}"]._style = copy.copy(gt)
            ws[f"H{r}"] = val
            ws.merge_cells(f"H{r}:L{r}")
        ws.row_dimensions[r].height = 18 if DOC else 24
        for c in "BCEH":
            a = copy.copy(ws[f"{c}{r}"].alignment)
            ws[f"{c}{r}"].alignment = Alignment(horizontal="left", vertical="center",
                                                indent=1 if c in "CH" else 0, wrap_text=False)
    ws["C4"] = d["ngay_bao_cao"]; ws["C5"] = d["ho_ten"]
    ws["C6"] = d.get("chuc_danh", ""); ws["C7"] = d.get("ky", d["ngay_bao_cao"])
    ws["B14"] = "Quản lý điều chỉnh (tối đa ±5 điểm)"  # khớp công thức C15 của mẫu
    for c in ("D8", "D11", "D12"):  # bỏ chữ gợi ý mờ của mẫu
        ws[c].value = None
    ws["D15"] = '=IF(C15="","",IF(C15>=95,"AA",IF(C15>=80,"A",IF(C15>=70,"B",IF(C15>=50,"C","D")))))'
    ws["D15"].font = copy.copy(ws["C15"].font)
    ws["D15"].alignment = Alignment(horizontal="center", vertical="center")
    ws["K18"] = "File đính kèm (nếu có)"
    for r in range(8, 16):
        a = ws[f"B{r}"].alignment
        ws[f"B{r}"].alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
        ws.row_dimensions[r].height = cao((ws[f"B{r}"].value, 40), toi_thieu=20) if DOC \
            else max(ws.row_dimensions[r].height or 0, 26)
    if not DOC:
        ws.row_dimensions[10].height = 44
    ws.row_dimensions[18].height = 48 if DOC else 44
    ws["C11"] = d.get("so_loi", 0); ws["C12"] = d.get("so_vang", 0)
    ws["C14"] = d.get("dieu_chinh", 0); ws["D14"] = d.get("ly_do", "")

    # ---- Lấy kiểu dáng các dòng mẫu rồi xoá toàn bộ phần dưới dòng 18
    mau_dong = {k: r for k, r in dict(viec=19, cong=34, tieude2=36, dau2=37, dong2=38,
                                       tieude3=43, dau3=44, dong3=45, cong3=55, ky=57, ky2=58).items()}
    kieu = {}
    for k, r in mau_dong.items():
        kieu[k] = {
            "style": {c: copy.copy(ws[f"{c}{r}"]._style) for c in COLS},
            "value": {c: ws[f"{c}{r}"].value for c in COLS},
            "merge": [(m.min_col, m.max_col) for m in ws.merged_cells.ranges if m.min_row == r == m.max_row],
            "height": ws.row_dimensions[r].height,
        }
    for m in [m for m in ws.merged_cells.ranges if m.min_row >= 19]:
        ws.unmerge_cells(str(m))
    for r in range(19, ws.max_row + 1):
        for c in COLS:
            ws[f"{c}{r}"].value = None
            ws[f"{c}{r}"]._style = copy.copy(ws["A1"]._style)
        ws.row_dimensions[r].height = None

    def dat(r, k, values=None, height=None):
        s = kieu[k]
        for c in COLS:
            ws[f"{c}{r}"]._style = copy.copy(s["style"][c])
            ws[f"{c}{r}"].value = (values or {}).get(c, s["value"][c] if values is None else None)
        for a, b in s["merge"]:
            ws.merge_cells(start_row=r, start_column=a, end_row=r, end_column=b)
        ws.row_dimensions[r].height = height or s["height"]

    # ---- Mục I
    r = 19
    dau = r
    for x in cv:
        if x.get("nhom"):
            dat(r, "viec", {"B": x["ten"]}, height=cao((x["ten"], CW["nhom"]), toi_thieu=28))
            for c in COLS[1:]:
                ws[f"{c}{r}"].fill = NHOM_FILL
            ws[f"B{r}"].font = Font(name=TNR, size=14, bold=True)
            ws.merge_cells(f"B{r}:L{r}")
            ws[f"B{r}"].alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, shrink_to_fit=False)
        else:
            dat(r, "viec", {
                "B": x["ten"], "C": x.get("loai", "Chính"), "D": x["dvt"],
                "E": x["ke_hoach"], "F": x["thuc_hien"], "G": x["trong_so"],
                "H": f'=IF(OR(B{r}="",E{r}="",E{r}=0),"",MIN(N(F{r})/E{r},1))',
                "I": f'=IF(H{r}="","",G{r}*H{r}*100)',
                "J": "Có" if x.get("tre_han") else None,
                "K": x.get("file", ""), "L": x.get("ghi_chu", ""),
            }, height=cao((x["ten"], CW["ten"]), (x.get("ghi_chu"), CW["ghi_chu"]), (x.get("file"), CW["file"]), (x["dvt"], CW["dvt"])))
            ws[f"B{r}"].alignment = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)
        r += 1
    cuoi = r - 1
    dat(r, "cong", {"B": "Cộng", "G": f"=SUM(G{dau}:G{cuoi})", "I": f"=SUM(I{dau}:I{cuoi})",
                    "J": f'=COUNTIF(J{dau}:J{cuoi},"Có")'})
    ws["C8"] = f"=SUM(G{dau}:G{cuoi})"
    ws["C9"] = f"=SUM(I{dau}:I{cuoi})"
    ws["C10"] = f'=COUNTIF(J{dau}:J{cuoi},"Có")'
    r += 2

    # ---- Mục II (khổ dọc: sang trang mới để Mục II, III và phần ký liền một trang)
    if DOC and len(cv) <= 16:  # phiếu ngắn; phiếu dài để tự ngắt trang
        from openpyxl.worksheet.pagebreak import Break
        ws.row_breaks.append(Break(id=r - 1))
    dat(r, "tieude2"); r += 1
    dat(r, "dau2"); r += 1
    for i in range(max(len(kk), 1 if d.get('mot_trang') else 3)):
        x = kk[i] if i < len(kk) else {}
        h = cao((x.get("van_de"), CW["kk1"]), (x.get("nguyen_nhan"), CW["kk2"]), (x.get("kien_nghi"), CW["kk3"]))
        dat(r, "dong2", {"B": x.get("van_de"), "D": x.get("nguyen_nhan"), "J": x.get("kien_nghi")}, height=h)
        r += 1
    r += 1

    # ---- Mục III
    dat(r, "tieude3"); r += 1
    dat(r, "dau3"); r += 1
    dau3 = r
    for i in range(max(len(kh), 1 if d.get('mot_trang') else 5)):
        x = kh[i] if i < len(kh) else {}
        h = cao((x.get("ten"), CW["kh"]), (x.get("ghi_chu"), CW["kh_gc"]), (x.get("nguoi_giao"), CW["kh_ng"])) if x else 26
        dat(r, "dong3", {"B": x.get("ten"), "C": x.get("loai", "Chính") if x else None, "D": x.get("dvt"),
                         "E": x.get("ke_hoach"), "F": x.get("trong_so"), "G": x.get("thoi_han"),
                         "I": x.get("nguoi_giao"), "K": x.get("ghi_chu")}, height=h)
        ws[f"B{r}"].alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        r += 1
    dat(r, "cong3", {"B": "Cộng trọng số dự kiến", "F": f"=SUM(F{dau3}:F{r-1})"})
    cuoi3 = r - 1
    r += 2

    # ---- Chữ không sát viền ô: thụt 1 ký tự cho ô chữ căn trái, mọi ô đều xuống dòng, căn giữa theo chiều dọc
    for row in ws.iter_rows(min_row=19, max_row=r):
        for c in row:
            if c.value is None:
                continue
            a = c.alignment
            trai = a.horizontal in (None, "general", "left") and not isinstance(c.value, (int, float)) \
                and not re.fullmatch(r"\d{1,2}/\d{1,2}/\d{4}", str(c.value))
            if isinstance(c.value, str) and c.value.startswith("="):
                trai = False
            c.alignment = Alignment(horizontal="left" if trai else (a.horizontal or "center"),
                                    vertical="center", wrap_text=True, indent=1 if trai else 0)

    # ---- Ký tên
    dat(r, "ky", {"D": "NGƯỜI LẬP BÁO CÁO", "K": "QUẢN LÝ TRỰC TIẾP DUYỆT"}); r += 1
    dat(r, "ky2", {"D": "(Ký, ghi rõ họ tên)", "K": "(Ký, ghi rõ họ tên)"}); r += 4
    ws[f"D{r}"] = d["ho_ten"]
    ws[f"D{r}"].font = Font(name=TNR, size=14, bold=True)
    ws[f"D{r}"].alignment = Alignment(horizontal="center")
    for c in "DK":
        ws[f"{c}{r-4}"].alignment = Alignment(horizontal="center")
        ws[f"{c}{r-5}"].alignment = Alignment(horizontal="center")

    # ---- Khổ dọc: chữ 14 → 11 cho vừa bề ngang A4 dọc, dòng tiêu đề bảng cao hơn
    if DOC:
        for row in ws.iter_rows(min_row=1, max_row=r + 1):
            for c in row:
                if c.font and c.font.sz:
                    f = copy.copy(c.font)
                    f.sz = max(8, round(c.font.sz * 11 / 14))
                    c.font = f
        for rr in range(19, r):
            if ws[f"B{rr}"].value in ("Công việc / chỉ tiêu", "Khó khăn, vướng mắc phát sinh"):
                ws.row_dimensions[rr].height = 44 if ws[f"B{rr}"].value.startswith("Công") else 20

    # ---- Ràng buộc nhập liệu theo phạm vi mới
    ws.data_validations.dataValidation = []
    def dv(rng, **kw):
        v = DataValidation(allow_blank=True, **kw)
        for part in rng.split():
            v.add(part)
        ws.add_data_validation(v)
    dv(f"C{dau}:C{cuoi} C{dau3}:C{cuoi3}", type="list", formula1='"Chính,Phụ,Phát sinh"')
    dv(f"J{dau}:J{cuoi}", type="list", formula1='"Có"')
    dv(f"G{dau}:G{cuoi} F{dau3}:F{cuoi3}", type="decimal", formula1="0", formula2="1")
    dv(f"E{dau}:F{cuoi} E{dau3}:E{cuoi3}", type="decimal", operator="greaterThanOrEqual", formula1="0")
    dv("G4", type="list", formula1='"Ngày,Tuần,Tháng"')
    dv("C11:C12", type="whole", operator="greaterThanOrEqual", formula1="0")
    dv("C14", type="decimal", formula1="-5", formula2="5")

    ws.print_area = f"A1:L{r + 1}"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = "portrait" if DOC else "landscape"
    if DOC:
        # logo: neo lại vào góc phải (cột K) đúng tỉ lệ, không bị bóp theo cột hẹp
        from openpyxl.drawing.spreadsheet_drawing import OneCellAnchor, AnchorMarker
        from openpyxl.drawing.xdr import XDRPositiveSize2D
        for im in ws._images:
            w, h = 150, int(150 * im.height / im.width)
            im.width, im.height = w, h
            im.anchor = OneCellAnchor(_from=AnchorMarker(col=10, row=0, colOff=200000, rowOff=50000),
                                      ext=XDRPositiveSize2D(w * 9525, h * 9525))
        ws.page_margins.left = ws.page_margins.right = 0.4
        ws.page_margins.top = ws.page_margins.bottom = 0.5
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 1 if (d.get('mot_trang') and not DOC) else 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True

    os.makedirs(out_dir, exist_ok=True)
    ngay = datetime.strptime(d["ngay_bao_cao"], "%d/%m/%Y").strftime("%Y-%m-%d")
    import unicodedata
    loai = unicodedata.normalize("NFD", d.get("loai_ky", "Ngày")).encode("ascii", "ignore").decode()
    base = os.path.join(out_dir, f"KPI_{loai}_{ngay}")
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
        shutil.rmtree(tmp, ignore_errors=True)

    # ---- Bản tóm tắt dạng chữ (đọc được trên GitHub, làm căn cứ cho kỳ sau)
    diem = sum(x["trong_so"] * min(x["thuc_hien"] / x["ke_hoach"], 1) * 100 for x in viec if x["ke_hoach"])
    tru = 2 * sum(1 for x in viec if x.get("tre_han")) + 5 * d.get("so_loi", 0) + 2 * d.get("so_vang", 0)
    ct = max(0, min(100, diem - tru))
    chinh = max(0, min(100, ct + max(-5, min(5, d.get("dieu_chinh", 0)))))
    xl = next(k for m, k in [(95, "AA"), (80, "A"), (70, "B"), (50, "C"), (0, "D")] if chinh >= m)
    L = [f"# KPI {d.get('loai_ky', 'Ngày').lower()} {d['ngay_bao_cao']} – {d['ho_ten']}", "",
         f"Điểm hoàn thành {diem:.2f} · trừ {tru} · điều chỉnh {d.get('dieu_chinh', 0)} → **{chinh:.2f} ({xl})**", "",
         "## I. Công việc đã thực hiện", "",
         "| Công việc | Loại | ĐVT | KH | TH | Trọng số | Trễ hạn | Bằng chứng / ghi chú |",
         "|---|---|---|---|---|---|---|---|"]
    for x in cv:
        if x.get("nhom"):
            L.append(f"| **{x['ten']}** | | | | | | | |")
        else:
            L.append(f"| {x['ten']} | {x.get('loai','Chính')} | {x['dvt']} | {x['ke_hoach']} | {x['thuc_hien']} | "
                     f"{x['trong_so']:.0%} | {'Có' if x.get('tre_han') else ''} | {x.get('file','')} {x.get('ghi_chu','')} |")
    if kk:
        L += ["", "## II. Khó khăn, vướng mắc", "", "| Vướng mắc | Nguyên nhân | Kiến nghị |", "|---|---|---|"]
        L += [f"| {x.get('van_de','')} | {x.get('nguyen_nhan','')} | {x.get('kien_nghi','')} |" for x in kk]
    L += ["", "## III. Kế hoạch kỳ tiếp theo", "",
          "| # | Công việc | Loại | ĐVT | KH | Trọng số | Thời hạn | Người giao / phối hợp |",
          "|---|---|---|---|---|---|---|---|"]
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
