import openpyxl,sys,copy,json,re
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.hyperlink import Hyperlink
def HL(c,loc): c.hyperlink=Hyperlink(ref=c.coordinate,location=loc.lstrip('#'))
R,S,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
TREE=json.load(open(S+'/tree.json')); TG=json.load(open(S+'/targets.json'))
def num(x):
    try: return float(x)
    except: return None
src=R+'/0. Total_ MEP.xlsm'
wb=openpyxl.load_workbook(src)
for n in wb.sheetnames[1:]: del wb[n]
ws=wb['Tong hop']; wb._external_links=[]
for n in list(wb.defined_names.keys()): del wb.defined_names[n]
ws.print_area=None
TPL={k:[copy.copy(ws.cell(r,c)._style) for c in range(1,13)] for k,r in dict(sec=7,sys=8,grp=9,item=10,tot=56,rnd=57).items()}
HT={k:ws.row_dimensions[r].height for k,r in dict(sec=7,sys=8,grp=9,item=10,tot=56,rnd=57).items()}
ws.delete_rows(7,ws.max_row)
for r in range(1,7):
    for c in range(13,ws.max_column+1): ws.cell(r,c).value=None
ws['A2']=TG['A2']; ws['B4'].value=None
ws['A4']='HẠNG MỤC:  HỆ THỐNG CƠ ĐIỆN VÀ PCCC - CHI TIẾT GÓI THI CÔNG / GÓI THIẾT BỊ THEO DỰ TOÁN GỐC'
ws['K6']='Nguồn số liệu / Ghi chú'
ws.title='Tong hop goi'
thin=Side(style='thin',color='999999'); BD=Border(left=thin,right=thin,top=thin,bottom=thin)
F_PK=PatternFill('solid',fgColor='DDEBF7'); F_TB=PatternFill('solid',fgColor='FCE4D6'); F_HD=PatternFill('solid',fgColor='FFF2CC')
# ---------- issue notes ----------
ISS={
 'Máy phát điện dự phòng':'Lưu ý: bảng mua sắm đã có dòng "Lắp đặt, hiệu chỉnh, chạy thử" 250.000.000 đ, nhưng vẫn tính thêm lắp đặt + thí nghiệm theo Du toan LD → có thể trùng chi phí lắp đặt.',
 'HỆ THỐNG IBS':'Đơn giá = 0: file ghi "Nhà đầu tư thứ cấp và Nhà mạng sẽ cung cấp".',
 'Thiết bị căn hộ':'Điều hòa + quạt hút WC căn hộ: TM ghi điều hòa do chủ nhà tự đầu tư → cần xác nhận phạm vi.',
 'VẬT TƯ CĂN HỘ':'Gồm ống gas, ống nước ngưng căn hộ: TM ghi chủ nhà tự đầu tư → cần xác nhận phạm vi.',
 'Cấp điện, chiếu sáng căn hộ':'File căn hộ còn tiêu đề "PHẦN CẤP ĐIỆN PHÒNG HỌC VIÊN" (sao chép từ dự án khác).',
}
SYSNOTE={
 ('II','Hệ thống điều hòa không khí','Gxd'):'Lấy THCP xay dung!D20/1,1 như file gốc (D20 đã gồm VAT 8% + LT) → thấp hơn Gxdtt thực 11.780.142.712 đ.',
 ('II','Hệ thống tăng áp hút khói','Gxd'):'Lấy D20/1,1 như file gốc → thấp hơn Gxdtt thực 3.317.084.673 đ.',
 ('I','Hệ thống tăng áp hút khói','Gxd'):'Lấy D20/1,1 như file gốc → thấp hơn Gxdtt thực 1.661.483.100 đ.',
 ('II','Hệ thống thang máy','Gtb'):'Báo giá liệt kê FL1-FL3 nhưng file tổng hợp chỉ tính 01 thang chữa cháy; giá báo giá đã gồm VAT 8% nhưng vẫn cộng thêm VAT 10%; hiệu lực báo giá 60 ngày (đã hết).',
 ('I','Hệ thống thang máy','Gtb'):'Giá báo giá đã gồm VAT 8% nhưng tổng hợp vẫn cộng VAT 10%; hiệu lực báo giá 60 ngày (đã hết).',
 ('II','Hệ thống điện nhẹ (CT2.1+2.2+2.3)','Gtb'):'Kiểm soát xe CT2: phần lớn khối lượng = 0 (chỉ 01 barrier + 03 phần mềm) → cần rà soát.',
}
# ---------- detail sheets ----------
def mk_detail(title,name):
    d=wb.create_sheet(name)
    d['A1']=title; d['A1'].font=Font(b=True,size=13,name='Times New Roman')
    d['A2']=TG['A2']; d['A2'].font=Font(i=True,name='Times New Roman')
    d['A3']='Giá trị quy đổi trước thuế = Thành tiền theo file × Hệ số quy đổi. Hệ số = Giá trị gói trong file tổng hợp / Tổng thành tiền các dòng của gói (đưa về giá trị trước thuế, gồm chi phí chung, TNCTT, nhà tạm như file gốc).'
    d['A3'].font=Font(i=True,size=9,name='Times New Roman')
    hd=['Mã gói','STT (file)','Mã hiệu','Nội dung công việc / thiết bị','ĐVT','Khối lượng','Đơn giá (file)','Thành tiền theo file','Hệ số quy đổi','Giá trị quy đổi trước thuế','Nguồn / hãng / file','Phân loại']
    for i,h in enumerate(hd,1):
        c=d.cell(5,i,h); c.font=Font(b=True,name='Times New Roman',size=10); c.fill=F_HD; c.alignment=Alignment(wrap_text=True,horizontal='center',vertical='center'); c.border=BD
    for i,w in enumerate([12,7,11,62,8,11,15,17,10,18,30,16],1): d.column_dimensions[L(i)].width=w
    d.row_dimensions[5].height=32; d.freeze_panes='E6'
    return d,[6]
DT={}
def sheet_for(srcf):
    base=re.split(r'\.xls| - MS TBVT| \(Du toan',srcf)[0].strip()
    m=re.match(r'05092026 NOXH Yen So (CT[\d.]+)',base)
    if m: base='PCCC '+m.group(1)
    base=base.replace('Dien nhe (CT1.2) - 04.9.2026','Dien nhe CT1.2').replace('Dien nhe (CT2) - 04.9.2026','Dien nhe CT2').replace('TXLNT NOXH YEN SO','TXLNT')
    base=re.sub(r'^[0-9.]+ ','',base)
    base=re.sub(r'[\[\]:*?/\\]','',base)[:31]
    if base not in DT:
        DT[base]=mk_detail('CHI TIẾT THEO FILE: '+re.split(r' \(| - MS',srcf)[0],base)
        DT[base][0]['A4']='← Về sheet Tong hop goi'; HL(DT[base][0]['A4'],"#'Tong hop goi'!A1"); DT[base][0]['A4'].font=Font(u='single',color='0563C1',name='Times New Roman')
    return base
FN=Font(name='Times New Roman',size=10); FB=Font(name='Times New Roman',size=10,b=True); FI=Font(name='Times New Roman',size=10,i=True,color='555555')
EQ=re.compile(r'THIẾT BỊ|^ĐÈN|^Đèn|Công tắc|ổ cắm|^Modem|BÌNH NÓNG',re.I)
eq_rows=[]
def write_detail(which,code,path,node):
    kind,rows,sc,srcf=node['det']
    sn=sheet_for(srcf); d,cur=DT[sn]; r=cur[0]
    d.cell(r,1,code).font=FB; c=d.cell(r,4,path); c.font=FB
    for cc in range(1,13): d.cell(r,cc).fill=F_PK; d.cell(r,cc).border=BD
    d.cell(r,11,srcf).font=FI; top=r
    HL(d.cell(r,1),"#'Tong hop goi'!A1")
    r0=r+1; r+=1; head=''
    for x in rows:
        if kind=='xd':
            if x.get('k')=='H':
                head=x['ten']; c=d.cell(r,4,x['ten']); c.font=Font(name='Times New Roman',size=10,b=True,i=True)
                for cc in range(1,13): d.cell(r,cc).border=BD
                r+=1; continue
            vals=[code,x.get('stt'),x.get('ma'),x.get('ten'),x.get('dvt'),num(x.get('kl')),num(x.get('dg')),num(x.get('v'))]
            flag='Thiết bị trong DT thi công' if which=='TC' and (EQ.search(head or '') ) else ''
        else:
            it=x
            istb=bool(it.get('dvt')) and num(it.get('tt')) is not None
            vals=[code,it.get('stt'),'',it.get('ten'),it.get('dvt'),num(it.get('kl')),num(it.get('dg')),num(it.get('tt')) if istb else None]
            flag=''
            if not it.get('dvt'):
                c=d.cell(r,4,it['ten']); c.font=Font(name='Times New Roman',size=10,b=True,i=True)
                for cc in range(1,13): d.cell(r,cc).border=BD
                r+=1; continue
        for i,v in enumerate(vals,1):
            c=d.cell(r,i,v); c.font=FN; c.border=BD
        d.cell(r,4).alignment=Alignment(wrap_text=True,vertical='top')
        if vals[7] is not None:
            d.cell(r,9,sc).number_format='0.000000'; d.cell(r,10,f'=H{r}*I{r}')
        else:
            for cc in (4,5,6,7): d.cell(r,cc).font=FI
            d.cell(r,4).alignment=Alignment(wrap_text=True,vertical='top',indent=2)
        if kind=='tb': d.cell(r,11,x.get('nguon') or '').font=FN
        if flag: d.cell(r,12,flag).font=Font(name='Times New Roman',size=9,color='C00000'); eq_rows.append((d.title,r,code,path,head,vals))
        for cc in (6,): d.cell(r,cc).number_format='#,##0.###'
        for cc in (7,8,10): d.cell(r,cc).number_format='#,##0'
        for cc in range(1,13): d.cell(r,cc).border=BD
        r+=1
    c=d.cell(r,4,'Cộng '+code); c.font=FB
    d.cell(r,8,f'=SUM(H{r0}:H{r-1})').number_format='#,##0'; d.cell(r,10,f'=SUM(J{r0}:J{r-1})').number_format='#,##0'
    for cc in range(1,13): d.cell(r,cc).border=BD; d.cell(r,cc).font=FB
    cur[0]=r+2
    return f"='{d.title}'!J{r}", (d.title,top)
# ---------- tong hop ----------
rows=[]  # (lvl,stt,name,how,ky,val/formula,note,kind)
def tot(n): return n['val'] if not n['ch'] else sum(tot(c) for c in n['ch'])
def walk(n,code,lvl,grp,sheet,path):
    note=n.get('note','')
    for k,v in ISS.items():
        if n['name'].startswith(k) or (k in n['name'] and k.isupper()): note=(note+' | ' if note else '')+v
    i=len(rows); rows.append([lvl,code,n['name'],n.get('how') if not n['ch'] else None,n.get('ky'),None,note,'pk' if n['kind']=='pk' else ('sys' if n['kind']=='sys' else ('sub' if n['ch'] else 'leaf')),n])
    if n['kind']=='sys': path=n['name']
    elif n['kind']=='pk':
        sheet='TB' if n['ky']=='Gtb' else 'TC'; path=path+' / '+n['name']
        sn=SYSNOTE.get((grp,n['name'].replace('Gói thi công ','').replace('Gói thiết bị ',''),n['ky']))
        for (g,s,k),v in SYSNOTE.items():
            if g==grp and k==n['ky'] and n['name'][len('Gói thi công '):].lower()==s.lower(): sn=v
            if g==grp and k==n['ky'] and n['name'][len('Gói thiết bị '):].lower()==s.lower(): sn=v
        if sn: rows[i][6]=(rows[i][6]+' | ' if rows[i][6] else '')+sn
    else: path=path+' / '+n['name']
    if n['ch']:
        for j,c in enumerate(n['ch'],1): walk(c,f'{code}.{j}',lvl+1,grp,sheet,path)
    else:
        if n.get('det') and n['det'][0] in ('xd','tb'):
            f,(sn,top)=write_detail(sheet,code,path,n); rows[i][5]=f
            rows[i][6]=(rows[i][6]+' | ' if rows[i][6] else '')+f"Chi tiết: sheet '{sn}' dòng {top} (bấm để xem)"; rows[i].append(f"#'{sn}'!A{top}")
        elif n.get('det') and n['det'][0]=='lift':
            rows[i][3]=n['det'][2]; rows[i][4]=n['det'][1]; rows[i][5]='RATE'
        else: rows[i][5]=n['val']
for sec,secname,ky,grps in TREE:
    rows.append([0,sec,secname,None,ky,None,'','sec',None])
    for g,gname,ss in grps:
        rows.append([1,g,gname,None,None,None,'','grp',None])
        for j,s in enumerate(ss,1): walk(s,str(j),2,g,None,'')
# fix lvl0 path naming for pk notes
r0=7; pos=[r0+i for i in range(len(rows))]
STY={'sec':'sec','grp':'grp','sys':'sys','pk':'item','sub':'item','leaf':'item'}
def put(r,kind,vals):
    for c in range(1,13): ws.cell(r,c)._style=copy.copy(TPL[kind][c-1])
    ws.row_dimensions[r].height=None
    for c,x in vals.items(): ws.cell(r,c).value=x
for i,row in enumerate(rows):
    lvl,stt,name,d,e,f,note,kind,n=row[:9]; r=pos[i]
    vals={1:stt,2:name,11:note or None}
    if kind in ('leaf',):
        if f=='RATE': vals.update({4:d,5:e,6:f'=D{r}*E{r}'})
        else: vals.update({4:d,5:e,6:f})
        vals[10]=0.1; vals[7]=f'=F{r}*J{r}'
    else:
        if e: vals[5]=e
        kids=[pos[j] for j in range(i+1,len(rows)) if rows[j][0]==lvl+1 and all(rows[k][0]>lvl for k in range(i+1,j+1))]
        vals[6]='='+'+'.join(f'F{k}' for k in kids)
        vals[7]='='+'+'.join(f'G{k}' for k in kids)
    vals[8]=f'=F{r}+G{r}'
    put(r,STY[kind],vals)
    if len(row)>9: HL(ws.cell(r,11),row[9])
    b=ws.cell(r,2)
    if kind=='pk':
        for c in range(1,12): ws.cell(r,c).font=Font(name='Times New Roman',size=11,b=True,i=True,color='1F4E79' if n['ky']=='Gxd' else '833C0B'); ws.cell(r,c).fill=F_PK if n['ky']=='Gxd' else F_TB
    elif kind=='sub':
        for c in range(1,12): ws.cell(r,c).font=Font(name='Times New Roman',size=11,b=True)
    elif kind=='leaf':
        for c in range(1,12): ws.cell(r,c).font=Font(name='Times New Roman',size=11)
    b.alignment=Alignment(wrap_text=True,vertical='center',indent=max(0,lvl-2))
    ws.cell(r,11).alignment=Alignment(wrap_text=True,vertical='center'); ws.cell(r,11).font=Font(name='Times New Roman',size=9,i=True,u='single' if len(row)>9 else None,color='C00000' if 'Lưu ý' in (note or '') or '→' in (note or '') else ('0563C1' if len(row)>9 else '404040'))
    if kind=='leaf': ws.cell(r,10).number_format='0%'
    else: ws.cell(r,10).value=None
    for c in (4,6,7,8): ws.cell(r,c).number_format='#,##0'
secs=[pos[i] for i,x in enumerate(rows) if x[7]=='sec']
r=pos[-1]+2
put(r,'tot',{2:'Tổng cộng cơ điện (A)',5:'A',6:f'=F{secs[0]}',7:f'=G{secs[0]}',8:f'=H{secs[0]}'}); rA=r
put(r+1,'tot',{2:'Tổng cộng PCCC (B)',5:'B',6:f'=F{secs[1]}',7:f'=G{secs[1]}',8:f'=H{secs[1]}'})
put(r+2,'tot',{2:'Tổng cộng cơ điện và PCCC',5:'A+B',6:f'=F{rA}+F{rA+1}',7:f'=G{rA}+G{rA+1}',8:f'=H{rA}+H{rA+1}'})
put(r+3,'rnd',{2:'LÀM TRÒN:',6:f'=ROUND(F{r+2},-3)',7:f'=ROUND(G{r+2},-3)',8:f'=ROUND(H{r+2},-3)'})
# Tổng hợp gói thiết bị vs thi công
r2=r+5
ws.cell(r2,2,'ĐỐI CHIẾU').font=Font(name='Times New Roman',b=True,size=11)
tcs=[pos[i] for i,x in enumerate(rows) if x[7]=='pk' and x[8]['ky']=='Gxd']; tbs=[pos[i] for i,x in enumerate(rows) if x[7]=='pk' and x[8]['ky']=='Gtb']
for k,(lab,ls) in enumerate((('Tổng các gói thi công',tcs),('Tổng các gói thiết bị',tbs))):
    rr=r2+1+k; ws.cell(rr,2,lab).font=Font(name='Times New Roman',size=11)
    ws.cell(rr,6,'='+'+'.join(f'F{x}' for x in ls)).number_format='#,##0'
    ws.cell(rr,8,'='+'+'.join(f'H{x}' for x in ls)).number_format='#,##0'
ws.cell(r2+3,2,'Giá trị file tổng hợp gốc (A): 476.470.273.549 đ trước thuế - phần A phải khớp').font=Font(name='Times New Roman',size=10,i=True)
for c in range(13,60):
    for rr in range(1,r2+6): ws.cell(rr,c).value=None
ws.column_dimensions['B'].width=62; ws.column_dimensions['K'].width=70
ws.freeze_panes='C7'
# ---------- sheet thiết bị trong DT thi công ----------
e=wb.create_sheet('TB trong DT thi cong')
e['A1']='CÁC THIẾT BỊ NẰM TRONG DỰ TOÁN THI CÔNG (không nằm trong gói thiết bị) - trích từ các sheet chi tiết theo file'; e['A1'].font=Font(b=True,size=13,name='Times New Roman')
e['A2']='Theo cách lập của file gốc, các thiết bị này (đèn, ổ cắm, thiết bị vệ sinh, bình nóng lạnh, đồng hồ nước, thiết bị mạng...) được tính trong Du toan XD, tức thuộc gói thi công. Nếu tách mua sắm riêng thì lấy từ danh sách này.'
e['A2'].font=Font(i=True,size=9,name='Times New Roman')
hd=['Mã gói','Hệ thống / gói','Nhóm (tiêu đề trong file)','Nội dung','ĐVT','Khối lượng','Đơn giá (file)','Thành tiền theo file','Giá trị quy đổi trước thuế']
for i,h in enumerate(hd,1):
    c=e.cell(4,i,h); c.font=Font(b=True,name='Times New Roman',size=10); c.fill=F_HD; c.border=BD; c.alignment=Alignment(wrap_text=True,horizontal='center')
for i,w in enumerate([12,45,30,55,8,11,15,17,18],1): e.column_dimensions[L(i)].width=w
rr=5
for which,r,code,path,head,vals in eq_rows:
    pass
for which,r,code,path,head,vals in eq_rows:
    for i,v in enumerate([code,path,head,vals[3],vals[4],vals[5],vals[6],vals[7]],1):
        c=e.cell(rr,i,v); c.font=FN; c.border=BD
    e.cell(rr,9,f"='{which}'!J{r}"); HL(e.cell(rr,4),f"#'{which}'!A{r}")
    for cc in (7,8,9): e.cell(rr,cc).number_format='#,##0'
    e.cell(rr,9).border=BD; e.cell(rr,4).alignment=Alignment(wrap_text=True); e.cell(rr,2).alignment=Alignment(wrap_text=True)
    rr+=1
e.cell(rr,4,'Tổng cộng').font=FB; e.cell(rr,9,f'=SUM(I5:I{rr-1})').number_format='#,##0'; e.cell(rr,9).font=FB
e.freeze_panes='E5'
wb.move_sheet(e,offset=-(len(wb.sheetnames)-2))
for d,_ in DT.values():
    d.page_setup.orientation='landscape'; d.page_setup.fitToWidth=1; d.page_setup.fitToHeight=0; d.sheet_properties.pageSetUpPr.fitToPage=True
wb.save(OUT); print('saved',OUT,wb.sheetnames,len(eq_rows))
