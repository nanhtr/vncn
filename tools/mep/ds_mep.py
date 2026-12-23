import sys
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
out=sys.argv[1]
H=["STT","Nhóm","Tên viết tắt","Tên đầy đủ","Trụ sở","Website","Email","Điện thoại",
   "Thế mạnh / lĩnh vực","Dự án chung cư, nhà ở tiêu biểu","Xếp hạng, ghi nhận",
   "Đánh giá so với KD","Mức so với KD","Ưu tiên mời","Độ tin cậy thông tin","Nguồn"]
KD=["0","Mốc so sánh","KD Việt Nam","Công ty Cổ phần Xây dựng & Kỹ thuật KD Việt Nam","Số nhà 24 liền kề 20 KĐT Văn Khê, P. Hà Đông, Hà Nội","","","024 3552 8328",
 "Cơ điện (điện, điều hòa, PCCC); đã ký HĐ cung cấp điện với VNCN E&C (HĐ số 28/HĐ/VNCNE&C/KD ngày 13/7/2026)",
 "Nhà máy Pegatron, Qisda; chung cư Ban Cơ yếu (theo trang tuyển dụng, chưa chắc cùng pháp nhân)","Không có tên trong Top 10 Vietnam Report",
 "Đơn vị đang được giao đặt chờ cơ điện phần ngầm","Mốc","—","Trung bình","jobsgo.vn; HĐ 28/HĐ/VNCNE&C/KD"]
R=[
# đã mời
["Đã mời","Sigma","Công ty Cổ phần Kỹ thuật Sigma","Tầng 27, tòa A, HUDTOWER, 37 Lê Văn Lương, Thanh Xuân, Hà Nội","sigma.net.vn","sme@sigma.net.vn","024 3928 8683",
 "Tổng thầu cơ điện dân dụng, công nghiệp; trụ sở Hà Nội","Đã từng ký HĐ cơ điện với VNCN (2014)","Top 10 nhà thầu cơ điện uy tín 2025 (Vietnam Report)",
 "Quy mô lớn hơn, kinh nghiệm cao tầng nhiều hơn; đã có quan hệ với EC","Hơn","Đã mời","Cao","sigma.net.vn/lien-he; vietnamreport.net"],
["Đã mời","Hawee","Công ty TNHH Hawee Cơ Điện","Lô D2, khu đấu giá QSDĐ, P. Vạn Phúc, Hà Đông, Hà Nội","hawee.com.vn","info@hawee.com.vn","024 3311 7744",
 "Tổng thầu cơ điện khu đô thị, chung cư phía Bắc","The Sola Park (Vinhomes); Lumi Hà Nội (CapitaLand, 9 tháp 29–35 tầng); Sails Tower Sông Nhuệ","Top 10 nhà thầu cơ điện 7 năm liên tiếp; Top 10 2025",
 "Hơn rõ về chung cư cao tầng quy mô lớn ở Hà Nội; giá có thể cao","Hơn","Đã mời","Trung bình (chưa có MST; email theo danh bạ 2023)","me.hawee.com.vn; yellowpages.vn"],
["Đã mời","Searefico","Công ty Cổ phần Searefico (mã CK SRF)","253 Hoàng Văn Thụ, Tân Bình, TP.HCM","searefico.com","info@searefico.com","028 3822 7260",
 "Cơ điện, HVAC, PCCC; niêm yết HoSE","West Bay Sky Residences – Ecopark; tổ hợp căn hộ cao cấp Tây Hồ (2025)","Top 3 nhà thầu cơ điện uy tín 2026; Top 10 2025",
 "Hơn về quy mô, tài chính minh bạch; trụ sở TP.HCM, giá cao, cần hỏi bộ máy ngoài Bắc","Hơn","Đã mời","Trung bình (email theo danh bạ)","searefico.com; vietnamreport.net"],
["Sếp giới thiệu","Kinden","Công ty TNHH Kinden Việt Nam (vốn Nhật – tập đoàn Kinden)","Tòa nhà CMC, P. Dịch Vọng Hậu, Cầu Giấy, Hà Nội (danh bạ ghi tầng 5 / tầng 15)","kinden.com.vn","","024 3934 2535; 024 3934 2562",
 "Thiết kế, thi công điện, điều hòa, thông gió, cấp thoát nước công trình dân dụng, công nghiệp; nhà thầu cơ điện Nhật hàng đầu tại VN","Chủ yếu nhà máy, văn phòng vốn Nhật; chưa thấy chung cư NOXH","Công ty con tập đoàn Kinden (Nhật)",
 "Hơn về kỹ thuật, quản lý chất lượng; giá thường cao, quen khách Nhật – cần hỏi có nhận chung cư NOXH không","Hơn","Cao (sếp giới thiệu)","Trung bình (địa chỉ danh bạ cũ 2018)","kinden.com.vn; yellowpages.vn; vietnamworks.com"],
["Sếp giới thiệu","Thăng Tiến","Công ty Cổ phần Kỹ thuật Thăng Tiến","Tầng 21, tòa IDMC, 15 Phạm Hùng, Mỹ Đình 2, Nam Từ Liêm, Hà Nội","thangtien.vn","info@thangtien.vn","024 3787 0930",
 "Tư vấn thiết kế, cung cấp, lắp đặt cơ điện, PCCC công nghiệp và nhà cao tầng; thành lập 2002; >1.100 nhân sự; chi nhánh Hải Phòng, Đà Nẵng, TP.HCM, Campuchia","Tòa văn phòng SSI Hà Nội (~2,5 triệu USD, cơ điện + PCCC); Khách sạn Hilton Hà Nội Opera (~9 triệu USD); chưa thấy chung cư","—",
 "Hơn về quy mô nhân sự, có cao tầng và PCCC ở Hà Nội; cần xem kinh nghiệm chung cư","Hơn","Cao (sếp giới thiệu)","Trung bình (tự giới thiệu; liên hệ theo danh bạ 06/2023)","thangtien.vn; yellowpages.vn"],
["Sếp giới thiệu","Việt Nhật","Công ty Cổ phần Đầu tư Xây dựng và Công nghệ Việt Nhật (Viet Nhat E&C JSC) – khả năng cao; cần hỏi sếp. Có thể là Công ty TNHH Thương mại Cơ điện Việt Nhật (ĐKKD 0102041014, 2009) đổi tên/chuyển đổi – chưa xác minh","Phú Diễn, Hà Nội (theo tin tuyển dụng)","","","",
 "Xây dựng và xây lắp cơ điện: thiết kế, thi công, lắp đặt văn phòng, nhà xưởng, nhà máy; thành lập 2009; 100–499 nhân sự","Nhà máy điện tử Meiko (Hà Nội); TTTM Aeon Mall Long Biên; chưa thấy chung cư","—",
 "Tương đương KD (quy mô vừa, thiên về nhà máy, TTTM); chưa có kinh nghiệm chung cư","Tương đương","Cao (sếp giới thiệu)","Thấp (chỉ từ trang tuyển dụng)","vietnamworks.com; jobsgo.vn; vietnhat4me.wordpress.com"],
# mới - nhóm lớn
["Nhóm lớn","Alphanam E&C","Công ty Cổ phần Alphanam E&C (mã CK AME)","Hà Nội","alphanamec.com.vn","","",
 "Cơ điện MEPF: cung cấp thiết bị, lắp đặt; niêm yết","ICON 40 Hạ Long; MEPF khối nhà ở xã hội Golden City An Giang GĐ2 (2023)","Top 10 nhà thầu cơ điện 2024 (hạng 6), 2025; Top 500 DN lớn nhất VN",
 "Hơn về quy mô; có kinh nghiệm NOXH – sát với dự án","Hơn","Cao","Trung bình","vietnamreport.net; tinnhanhchungkhoan.vn; alphanamec.com.vn"],
["Nhóm lớn","HVC","Công ty Cổ phần Đầu tư và Công nghệ HVC","Hà Nội","hvcgroup.net","","",
 "Tổng thầu cơ điện chung cư, văn phòng","Tổng thầu cơ điện Galia Hanoi – tổ hợp căn hộ 33 tầng (CĐT Tân Á Đại Thành)","Top 10 nhà thầu cơ điện 2025",
 "Hơn; có chung cư cao tầng ở Hà Nội, quy mô gần với dự án","Hơn","Cao","Trung bình","hvcgroup.net; thitruongtaichinhtiente.vn"],
["Nhóm lớn","TDI Cons","Công ty TDI Cons (TDI Group) – chưa xác minh tên pháp nhân","Hà Nội","tdicons.vn","","",
 "Tổng thầu cơ điện; tự giới thiệu khoảng 1.000 kỹ sư","Chưa thấy dự án chung cư cụ thể","Top 10 nhà thầu cơ điện uy tín 2026; Top 10 nhà thầu uy tín 2026",
 "Hơn về quy mô nhân sự; cần xem hồ sơ dự án nhà ở","Hơn","Trung bình","Trung bình","vietnamreport.net; vnexpress.net"],
["Nhóm lớn","Ecoba MEP","Công ty TNHH Cơ điện Ecoba","Cầu Giấy, Hà Nội","","","",
 "Cơ điện thuộc hệ sinh thái Ecoba (tổng thầu xây dựng)","Chưa thấy dự án cụ thể; đang tuyển nhân sự dự án Hà Nội, Hưng Yên","Top 10 nhà thầu cơ điện 2025",
 "Tương đương hoặc hơn; ở Hà Nội, quen làm với tổng thầu xây dựng","Tương đương – Hơn","Trung bình","Thấp","thitruongtaichinhtiente.vn; jobsgo.vn"],
["Nhóm lớn","Hòa Bình (HBC)","Công ty Cổ phần Tập đoàn Xây dựng Hòa Bình – mảng cơ điện","TP.HCM","hbcg.vn","","",
 "Tổng thầu xây dựng có mảng MEP, PCCC","Tổng thầu MEP, PCCC chung cư Khu Đầm Liễng, Hoàng Mai, Hà Nội (CĐT Tân Á Đại Thành)","—",
 "Hơn về quy mô; là tổng thầu xây dựng (có thể cạnh tranh vai trò); cần xem tình hình tài chính","Hơn","Thấp","Trung bình","kinhtechungkhoan.vn"],
["Nhóm lớn","REE M&E","Công ty Cổ phần Dịch vụ & Kỹ thuật Cơ điện lạnh R.E.E","Tầng 2, Etown 5, 364 Cộng Hòa, Tân Bình, TP.HCM","reecorp.com","","",
 "Nhà thầu cơ điện hàng đầu, thuộc REE Corp","Nhiều dự án cao cấp","Top 10 nhà thầu cơ điện 2025",
 "Hơn rõ; giá thường cao, ít phù hợp NOXH","Hơn","Thấp","Trung bình","yellowpages.com.vn; thitruongtaichinhtiente.vn"],
["Nhóm lớn","Đoàn Nhất","Công ty Cổ phần Cơ điện Đoàn Nhất","Chưa xác minh","doannhat.com","","",
 "Cơ điện dân dụng, công nghiệp","Chưa thấy dự án cụ thể","Top 10 nhà thầu cơ điện 2025",
 "Có thể tương đương hoặc hơn; cần hồ sơ năng lực","Tương đương – Hơn","Thấp","Thấp","yellowpages.vn; thitruongtaichinhtiente.vn"],
["Nhóm lớn","Vân Khánh","Công ty Cổ phần Tập đoàn Đầu tư – Thương mại và Xây dựng Vân Khánh","Chưa xác minh","","","",
 "Xây dựng, cơ điện (M&E)","Chưa thấy dự án cụ thể","Top 10 nhà thầu cơ điện 2024, 2025",
 "Có thể tương đương hoặc hơn; cần hồ sơ năng lực","Tương đương – Hơn","Thấp","Thấp","thitruongtaichinhtiente.vn; jobsgo.vn"],
["Nhóm lớn","HEM","Công ty Cổ phần Chế tạo Điện Cơ Hà Nội","Hà Nội","hem.com.vn","","",
 "Chủ yếu sản xuất động cơ, thiết bị điện; có mảng cơ điện","Chưa thấy dự án chung cư","Top 10 nhà thầu cơ điện 2025",
 "Mạnh về sản xuất thiết bị, chưa rõ năng lực thi công chung cư","Chưa rõ","Thấp","Thấp","thitruongtaichinhtiente.vn"],
# nhóm vừa
["Nhóm vừa","Dseatech","Dseatech Group – chưa xác minh tên pháp nhân","Hà Nội","dseatech.vn","","",
 "Tổng thầu cơ điện chung cư","CT3 Cổ Nhuế (The Sparks); CT07 Dương Nội; Tam Trinh; Minh Khai; Hinode City; GFS Tower; Millennium","—",
 "Tương đương; nhiều chung cư ở Hà Nội, giá có thể dễ chịu","Tương đương","Cao","Trung bình (tự giới thiệu)","dseatech.vn"],
["Nhóm vừa","Conimec","Công ty Cổ phần Kỹ thuật Cơ điện Conimec","Hà Nội","conimec.vn","","",
 "Nhà thầu cơ điện (M&E)","KĐT Bắc An Khánh (Splendora); The Authentic – Tư Đình, Long Biên","—",
 "Tương đương; có dự án nhà ở tại Hà Nội","Tương đương","Trung bình","Trung bình (tự giới thiệu)","conimec.vn"],
["Nhóm vừa","GTECH","Công ty GTECH – chưa xác minh tên pháp nhân","TP.HCM","gtech.vn","","",
 "Cơ điện trọn gói chung cư","Gói cơ điện trọn gói chung cư cao tầng CITIALTO (CĐT Kiến Á, 2024)","—",
 "Tương đương; trụ sở TP.HCM","Tương đương","Trung bình","Trung bình","gtech.vn"],
["Nhóm vừa","ASV Việt Nam","Công ty ASV Việt Nam – chưa xác minh tên pháp nhân","Hà Nội","asvvietnam.com.vn","","",
 "Nhà thầu cơ điện M&E","Summit Building (Trần Duy Hưng); Handico Tower","—",
 "Tương đương hoặc thấp hơn; dự án ít hơn","Tương đương – Kém","Thấp","Thấp (tự giới thiệu)","asvvietnam.com.vn"],
["Nhóm vừa","CDH Hà Nội","Công ty Cổ phần Tư vấn & Xây lắp CDH Hà Nội","Hà Nội","","","",
 "Cơ điện MEP, HVAC","Chưa thấy dự án lớn","—",
 "Kém hơn; chỉ có thông tin danh bạ","Kém","Thấp","Thấp","yellowpages.vn"],
["Chưa xác minh","Coteccons","Công ty Cổ phần Xây dựng Coteccons – mảng cơ điện","TP.HCM","coteccons.vn","","",
 "Tổng thầu xây dựng lớn có mảng MEP","Chưa tìm được nguồn về gói cơ điện riêng","—",
 "Hơn về quy mô; là tổng thầu xây dựng, ít nhận thầu phụ cơ điện","Hơn","Thấp","Thấp","Hiểu biết chung, chưa có nguồn"],
]
wb=Workbook(); ws=wb.active; ws.title="Danh sách"
thin=Side(style="thin",color="808080"); B=Border(left=thin,right=thin,top=thin,bottom=thin)
F=lambda **k: Font(**{"name":"Times New Roman","size":11,**k})
ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=len(H))
ws["A1"]="DANH SÁCH NHÀ THẦU CƠ ĐIỆN (MEP) – PCCC THAM KHẢO MỜI CHÀO GIÁ – DỰ ÁN NOXH YÊN SỞ (CT1.2, CT2)"
ws["A1"].font=F(bold=True,size=13); ws["A1"].alignment=Alignment(horizontal="center")
ws.merge_cells(start_row=2,start_column=1,end_row=2,end_column=len(H))
ws["A2"]="Cập nhật 22/12/2026. Thông tin tra cứu công khai (website, danh bạ, báo, Vietnam Report); cần đối chiếu hồ sơ năng lực khi nhận chào giá. Ô trống = chưa tìm được, cần gọi xác minh."
ws["A2"].font=F(italic=True,size=10); ws["A2"].alignment=Alignment(horizontal="center",wrap_text=True)
ws.row_dimensions[2].height=28
hr=4
for i,h in enumerate(H,1):
    c=ws.cell(hr,i,h); c.font=F(bold=True,color="FFFFFF"); c.fill=PatternFill("solid",fgColor="1F4E78")
    c.alignment=Alignment(horizontal="center",vertical="center",wrap_text=True); c.border=B
ws.row_dimensions[hr].height=32
rows=[KD]+[[str(i)]+r for i,r in enumerate(R,1)]
fills={"Mốc so sánh":"FFF2CC","Đã mời":"E2EFDA","Sếp giới thiệu":"DDEBF7"}
lv={"Hơn":"C6EFCE","Tương đương":"FFEB9C","Tương đương – Hơn":"DDEBF7","Tương đương – Kém":"FCE4D6","Kém":"FFC7CE","Chưa rõ":"EDEDED","Mốc":"FFF2CC"}
pr={"Cao (sếp giới thiệu)":"C6EFCE","Cao":"C6EFCE","Trung bình":"FFEB9C","Thấp":"FCE4D6"}
for r,row in enumerate(rows,hr+1):
    for i,v in enumerate(row,1):
        c=ws.cell(r,i,int(v) if i==1 and v.isdigit() else v); c.font=F(bold=(i==3)); c.border=B
        c.alignment=Alignment(vertical="top",wrap_text=True,horizontal="center" if i in(1,2,13,14) else "left")
        if row[1] in fills: c.fill=PatternFill("solid",fgColor=fills[row[1]])
    if row[12] in lv: ws.cell(r,13).fill=PatternFill("solid",fgColor=lv[row[12]])
    if row[13] in pr: ws.cell(r,14).fill=PatternFill("solid",fgColor=pr[row[13]])
import math
W=[5,11,13,30,28,17,20,14,30,40,28,38,13,11,16,28]
for i,w in enumerate(W,1): ws.column_dimensions[get_column_letter(i)].width=w
for r,row in enumerate(rows,hr+1):
    ws.row_dimensions[r].height=15*max(math.ceil(len(str(v))/(W[i]*0.95)) for i,v in enumerate(row))+4
ws.freeze_panes="D5"; ws.auto_filter.ref=f"A{hr}:{get_column_letter(len(H))}{hr+len(rows)}"
ws.page_setup.orientation="landscape"; ws.page_setup.paperSize=9; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.print_title_rows=f"{hr}:{hr}"
n=ws.max_row+2
notes=["Ghi chú:",
"- Mức so với KD: Hơn / Tương đương / Kém – đánh giá sơ bộ theo quy mô, kinh nghiệm chung cư cao tầng, hiện diện tại Hà Nội.",
"- Ưu tiên mời: Cao = nên mời ngay; Trung bình = mời nếu cần thêm báo giá; Thấp = dự phòng (giá cao, xa, hoặc thiếu thông tin).",
"- Top 10 nhà thầu cơ điện uy tín 2025 (Vietnam Report, 24/4/2025): REE, Hawee, Sigma, Alphanam E&C, Searefico, Đoàn Nhất, Vân Khánh, HVC, Chế tạo Điện Cơ Hà Nội, Ecoba. Năm 2026 có thêm TDI Cons; Searefico hạng 3.",
"- Gói thầu khoảng 534 tỷ (chưa VAT): khi mời yêu cầu hồ sơ năng lực, chứng chỉ năng lực hoạt động xây dựng, BCTC 03 năm, công trình chung cư cao tầng tương tự.",
"- Chưa có đơn vị nào tìm được thông tin đã làm cơ điện NOXH tại Hà Nội; Alphanam E&C có MEPF khối NOXH Golden City An Giang."]
for k,t in enumerate(notes):
    ws.merge_cells(start_row=n+k,start_column=1,end_row=n+k,end_column=len(H))
    c=ws.cell(n+k,1,t); c.font=F(bold=(k==0),italic=(k>0),size=10)
wb.save(out); print("ok",len(rows))
