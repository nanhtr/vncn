import openpyxl,sys,glob,os,json,warnings,re
warnings.filterwarnings('ignore')
R=sys.argv[1]; out=sys.argv[2]
norm=lambda s: re.sub(r'\s+',' ',str(s)).strip() if s is not None else ''
res={}
for f in sorted(glob.glob(R+'/**/*.xls[xm]',recursive=True)):
    if 'Total_' in f or 'BOQ' in f: continue
    wb=openpyxl.load_workbook(f,data_only=True)
    for SN in ('Du toan XD','Du toan LD'):
      if SN not in wb.sheetnames: continue
      ws=wb[SN]
      hdr=None
      for r in range(1,12):
          if norm(ws.cell(r,6).value).upper().startswith('NỘI DUNG'): hdr=r;break
      if not hdr: continue
      # find total col: header row+2 has '[7]=[5]*[6]'
      tc=None
      for c in range(15,40):
          if tc is None and norm(ws.cell(hdr+2,c).value).startswith('[7]'): tc=c
      rows=[]
      for r in range(hdr+3,ws.max_row+1):
          name=norm(ws.cell(r,6).value); stt=norm(ws.cell(r,2).value)
          if stt=='TC' or name=='Tổng cộng': rows.append(dict(k='TOTAL',v=ws.cell(r,tc).value or ws.cell(r,24).value)); break
          kl=ws.cell(r,8).value; v=ws.cell(r,tc).value
          if not name: continue
          isitem = stt not in ('','*') and isinstance(v,(int,float))
          if isitem: rows.append(dict(k='I',r=r,vl=ws.cell(r,20).value,nc=ws.cell(r,22).value,m=ws.cell(r,23).value,stt=stt,ma=norm(ws.cell(r,4).value),ten=name,dvt=norm(ws.cell(r,7).value),kl=kl,dg=ws.cell(r,19).value,v=v))
          else: rows.append(dict(k='H',r=r,ten=name,mark=norm(ws.cell(r,5).value),kl=kl))
      res[os.path.relpath(f,R)+'::'+SN]=dict(tc=tc,rows=rows)
      print(os.path.relpath(f,R),SN,tc,len(rows))
json.dump(res,open(out,'w'),ensure_ascii=False,default=str)
