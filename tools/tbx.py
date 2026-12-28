import openpyxl,sys,glob,os,json,warnings,re
warnings.filterwarnings('ignore')
R=sys.argv[1]; out=sys.argv[2]
def norm(s): return re.sub(r'\s+',' ',str(s)).strip() if s is not None else ''
res={}
for f in sorted(glob.glob(R+'/**/*.xls[xm]',recursive=True)):
    if 'Total_' in f or 'BOQ' in f: continue
    wb=openpyxl.load_workbook(f,data_only=True)
    key=os.path.relpath(f,R); res[key]={}
    if 'MS TBVT-TN' in wb.sheetnames:
        ws=wb['MS TBVT-TN']; hdr=None
        for r in range(1,15):
            row=[norm(ws.cell(r,c).value).upper() for c in range(1,14)]
            if any('THÀNH TIỀN' in x and 'TRƯỚC' in x for x in row):
                hdr=r; cols={}
                for i,x in enumerate(row,1):
                    if x=='STT': cols['stt']=i
                    elif 'TÊN' in x: cols['ten']=i
                    elif 'ĐƠN VỊ' in x: cols['dvt']=i
                    elif 'KHỐI LƯỢNG' in x or x=='SỐ LƯỢNG': cols['kl']=i
                    elif 'ĐƠN GIÁ' in x: cols['dg']=i
                    elif 'THÀNH TIỀN' in x and 'TRƯỚC' in x: cols['tt']=i
                    elif 'NGUỒN' in x or 'GHI CHÚ' in x: cols.setdefault('nguon',i)
                break
        items=[]
        if hdr:
            for r in range(hdr+1,ws.max_row+1):
                g=lambda k: ws.cell(r,cols[k]).value if k in cols else None
                ten=norm(g('ten'))
                if not ten: continue
                if ten.startswith(('NGƯỜI','Ks.','Chứng chỉ')): break
                items.append(dict(r=r,stt=norm(g('stt')),ten=ten,dvt=norm(g('dvt')),kl=g('kl'),dg=g('dg'),tt=g('tt'),nguon=norm(g('nguon'))))
        res[key]['tb']=items
    for s in ('THCP thiet bi','THCP TB+XD'):
        if s in wb.sheetnames:
            ws=wb[s]; L=[]
            for r in range(1,ws.max_row+1):
                vals=[ws.cell(r,c).value for c in range(1,9)]
                txt=[norm(v) for v in vals]
                nums=[v for v in vals if isinstance(v,(int,float))]
                if any(txt) and nums: L.append([r]+txt[:4]+[nums[0] if nums else None])
            res[key][s]=L
    print(key, len(res[key].get('tb',[])))
json.dump(res,open(out,'w'),ensure_ascii=False,indent=0,default=str)
