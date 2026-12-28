import openpyxl,sys,copy,json,re
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
R,S,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
TB=json.load(open(S+'/tb.json')); XD=json.load(open(S+'/xd.json')); TG=json.load(open(S+'/targets.json'))
TH={int(k):v for k,v in TG['TH'].items()}
def num(x):
    try: return float(x)
    except: return None
# ---------------- generic helpers ----------------
def xd_groups(key,lvl1,lvl0=None,ignore=()):
    """Return list of groups [(name, [rows])] from Du toan XD/LD rows; rows: H/I dicts"""
    rows=XD[key]['rows']; groups=[]; cur=None; pre=''
    for x in rows:
        if x['k']=='TOTAL': break
        if x['k']=='H':
            t=x['ten']
            if lvl0 and re.search(lvl0,t): pre=t.capitalize()+' - '; continue
            if any(t.upper().startswith(i) for i in ignore): continue
            if re.search(lvl1,t) or cur is None:
                cur=[pre+t,[]]; groups.append(cur)
            cur[1].append(x)
        else:
            if cur is None: cur=['Khác',[]]; groups.append(cur)
            cur[1].append(x)
    return groups
def gsum(rows): return sum(num(x.get('v')) or 0 for x in rows if x['k']=='I')
def ld_blocks(key):
    rows=XD[key]['rows']; blocks=[]; cur=None
    for x in rows:
        if x['k']=='TOTAL': break
        if x['k']=='H' and x.get('mark')=='HM': cur=[x['ten'],[]]; blocks.append(cur); continue
        if x['k']=='H' and x.get('mark')=='TC': continue
        if cur is None: cur=['',[]]; blocks.append(cur)
        cur[1].append(x)
    return blocks
def tb_items(key):
    return TB[key]['tb']
def tb_is_item(it): return bool(it['dvt']) and num(it['tt']) is not None
def tb_groups(key,lvl1=None,lvl0=None):
    items=tb_items(key); groups=[]; cur=None; pre=''
    for it in items:
        t=it['ten']; u=t.upper()
        if u.startswith(('CỘNG CHI PHÍ','LÀM TRÒN','TỔNG CỘNG')): break
        if u.startswith('CHI PHÍ LẮP ĐẶT'):
            groups.append(['Chi phí lắp đặt thiết bị',[dict(it,dvt='gói',kl=1,dg=it['tt'])]]); continue
        if it['dvt']=='*': it=dict(it,dvt='')
        if not tb_is_item(it) and not it['dvt']:
            if lvl0 and re.search(lvl0,t): pre=t.capitalize()+' - '; continue
            if lvl1 and (re.search(lvl1,t.strip()) or re.search(lvl1,it['stt'] or 'ZZZ')):
                cur=[pre+t,[]]; groups.append(cur); continue
        if cur is None: cur=['Thiết bị',[]]; groups.append(cur)
        cur[1].append(it)
    return groups
def rename_dh(nodes):
    pub=True
    for n in nodes:
        u=n['name'].upper()
        if u.endswith('CĂN HỘ'): n['name']=n['name'].replace('CĂN HỘ','Thiết bị căn hộ (điều hòa cục bộ + quạt hút WC)').replace('Căn hộ','Thiết bị căn hộ (điều hòa cục bộ + quạt hút WC)'); pub=False
        elif pub and not u.startswith('CHI PHÍ'): n['name']='Khu công cộng - '+n['name'] if not n['name'].startswith('Phần') else n['name'].replace(' - ',' - Khu công cộng - ',1)
    return nodes
def tsum(rows): return sum(num(x['tt']) or 0 for x in rows if tb_is_item(x))
# ---------------- structures ----------------
# node: dict(name, kind in sys/pk/grp/item, val (leaf), note, children, detail=('xd'|'tb', rows, scale, src))
def N(name,kind,val=None,note='',ch=None,det=None,how='Dự toán',ky=None): return dict(name=name,kind=kind,val=val,note=note,ch=ch or [],det=det,how=how,ky=ky)
def xd_nodes(key,target,lvl1,lvl0=None,ignore=(),src=''):
    gs=xd_groups(key,lvl1,lvl0,ignore); tot=sum(gsum(r) for _,r in gs); sc=target/tot if tot else 0
    out=[]
    for name,rows in gs:
        v=gsum(rows)*sc
        if abs(v)<1: continue
        out.append(N(name[:1].upper()+name[1:],'item',v,src,det=('xd',rows,sc,src)))
    return out
def tb_nodes(key,lvl1=None,lvl0=None,src='',ld=None):
    gs=tb_groups(key,lvl1,lvl0); out=[]
    for name,rows in gs:
        v=tsum(rows)
        if abs(v)<1 and not any(tb_is_item(x) for x in rows): continue
        out.append(N(name[:1].upper()+name[1:],'item',v,src,det=('tb',rows,1,src)))
    return out
F={'CT1.2':dict(tot='CT1.2/0. Total_ Dien_CT 1.2.xlsm',xd='CT1.2/CT1.2_XD Capdien,chieusang.xlsm',ch='CT1.2/CT1.2_XD Canho_Capdien,cs.xlsm',mpd='CT1.2/CT1.2_TB May phat dien 600KVA.xlsm',tba='CT1.2/CT1.2_TB TBA+Tutrungthe.xlsm',bus='CT1.2/CT1.2_Thanhdan Bucway.xlsm',tu='CT1.2/CT1.2_TB Tudien+Kimthuset.xlsm')}
for t,p in (('CT2.1','2'),('CT2.2','1'),('CT2.3','1')):
    d=f'{t}/{p}.'
    F[t]=dict(xd=f'{d}1. {t}_XD Capdien,chieusang.xlsm',ch=f'{d}2. {t}_XD CanHo_Capdien,cs.xlsm',mpd=f'{d}3. {t}_TB May phat dien KVA.xlsm',tba=f'{d}4. {t}_TB TBA+Tutrungthe.xlsm',bus=f'{d}5. {t}_Thanhdan Bucway.xlsm',tu=f'{d}6. {t}_TB Tudien+Kimthuset.xlsm')
def elec(t):
    f=F[t]; T={int(k):v[1] for k,v in TG[t].items()}
    tc=[]
    tc.append(N('Cấp điện, chiếu sáng khu công cộng','grp',ch=xd_nodes(f['xd']+'::Du toan XD',T[9],r'^\d+\.|^HỆ THỐNG NỐI ĐẤT',ignore=('CUNG CẤP',),src=f['xd'].split('/')[-1]+' (Du toan XD)')))
    tc.append(N('Cấp điện, chiếu sáng căn hộ','grp',ch=xd_nodes(f['ch']+'::Du toan XD',T[10],r'.',ignore=('CUNG CẤP','PHẦN CẤP ĐIỆN PHÒNG'),src=f['ch'].split('/')[-1]+' (Du toan XD)')))
    for k,row,lab in (('mpd',12,'Cáp điện cấp nguồn máy phát điện'),('tba',14,'Cáp cấp nguồn và phụ kiện trạm biến áp')):
        bl=[b for b in ld_blocks(f[k]+'::Du toan LD') if 'CÁP' in b[0].upper()]
        rows=[x for b in bl for x in b[1]]
        tot=gsum(rows); sc=T[row]/tot
        gs=[]; cur=None
        for x in rows:
            if x['k']=='H' and x['ten'].isupper(): cur=[x['ten'],[]]; gs.append(cur)
            if cur is None: cur=['Cáp cấp nguồn',[]]; gs.append(cur)
            cur[1].append(x)
        ch=[N(n.capitalize(),'item',gsum(r)*sc,f[k].split('/')[-1]+' (Du toan LD - phần XD)',det=('xd',r,sc,f[k].split('/')[-1])) for n,r in gs if gsum(r)>0]
        tc.append(N(lab,'grp',ch=ch))
    tc.append(N('Chi phí nhà tạm để ở và điều hành thi công (0,85%)','item',T[15],'Total_Dien TT1.2!F15'))
    tb=[]
    for k,row,lab in (('mpd',19,'Máy phát điện dự phòng 600kVA (liên tục)/660kVA (dự phòng)'),('tba',20,'Trạm biến áp kiosk 1600kVA + tủ trung thế RMU 24kV'),('bus',21,'Thanh dẫn điện busway 1600A'),('tu',22,'Tủ điện hạ thế, tủ phân phối + kim thu sét')):
        its=tb_items(f[k]); gm=tsum([x for x in its if not x['ten'].upper().startswith(('CỘNG','LÀM TRÒN'))])
        bl=[b for b in ld_blocks(f[k]+'::Du toan LD') if 'CÁP' not in b[0].upper()]
        ldtot=sum(gsum(b[1]) for b in bl); A=T[row]; sc=(A-gm)/ldtot if ldtot else 0
        ch=[N('Mua sắm thiết bị','item',gm,f[k].split('/')[-1]+' - MS TBVT-TN',det=('tb',[x for x in its if not x['ten'].upper().startswith(('CỘNG','LÀM TRÒN'))],1,f[k].split('/')[-1]))]
        for b in bl:
            v=gsum(b[1])*sc
            if v>0.5: ch.append(N(('Lắp đặt thiết bị' if 'LẮP' in b[0].upper() else 'Thí nghiệm, hiệu chỉnh'),'item',v,f[k].split('/')[-1]+' - Du toan LD',det=('xd',b[1],sc,f[k].split('/')[-1])))
        if not bl or ldtot==0:
            if abs(A-gm)>1: ch.append(N('Lắp đặt thiết bị','item',A-gm,'chênh lệch THCP'))
        tb.append(N(lab,'grp',ch=ch))
    return tc,tb
def simple(dtkey,target,lvl1,lvl0=None,ignore=()):
    return xd_nodes(dtkey+'::Du toan XD',target,lvl1,lvl0,ignore,src=dtkey.split('/')[-1]+' (Du toan XD)')
def tb_with_ld(key,target,lvl1=None,lvl0=None):
    ch=tb_nodes(key,lvl1,lvl0,src=key.split('/')[-1]+' - MS TBVT-TN')
    gm=sum(c['val'] for c in ch)
    if target-gm>1:
        k2=key+'::Du toan LD'; rows=[x for x in XD.get(k2,{'rows':[]})['rows'] if x['k']!='TOTAL']
        tot=gsum(rows); sc=(target-gm)/tot if tot else 0
        ch.append(N('Chi phí lắp đặt thiết bị','item',target-gm,key.split('/')[-1]+' - Du toan LD',det=('xd',rows,sc,key.split('/')[-1]) if tot else None))
    return ch
def sysnode(name,tc,tb,tcnote='',tbnote=''):
    ch=[]
    if tc is not None: ch.append(N('Gói thi công '+name[0].lower()+name[1:],'pk',ch=tc,note=tcnote,ky='Gxd'))
    if tb is not None: ch.append(N('Gói thiết bị '+name[0].lower()+name[1:],'pk',ch=tb,note=tbnote,ky='Gtb'))
    return N(name,'sys',ch=ch)
# ---- CT1.2
DN12='Diennhe/Dien nhe (CT1.2) - 04.9.2026.xlsm'; DN2='Diennhe/Dien nhe (CT2) - 04.9.2026.xlsm'
DNL1=r'^HỆ THỐNG|^ĐIỆN NHẸ CĂN HỘ|^PHẦN CẤP ĐIỆN TỪ UPS'
CTNL1=r'^PHẦN NGẦM|^PHẦN NGOÀI NHÀ|^PHẦN THÂN|^KHỐI ĐẾ|^KHỬ TRÙNG|^THỬ ÁP LỰC'
DHL1=r'^Hệ thống thông gió thường|^Vật tư ống môi chất|^VẬT TƯ CĂN HỘ'; DHL0=r'^PHẦN NGẦM$|^PHẦN THÂN$'
TAL1=r'^Thông gió tầng hầm|^Cấp khí tăng áp'
TBDH1=r'^I\.\d|^II$|^CĂN HỘ$'
def ctn_tb(key,target): return tb_with_ld(key,target,lvl1=r'^PHẦN NGẦM|^PHẦN THÂN')
lifts=lambda n,fl:[N(f'Thang máy tải khách 1000kg, 23 điểm dừng, 120 m/ph (P1-P{n})','item',1270000000*n,'Báo giá Hồng Hà 27/08/2026 - GiantKONE; giá đã gồm VAT 8%',how='Báo giá',det=('lift',n,1270000000)),
                   N('Thang máy chữa cháy 1350kg, 23 điểm dừng (FL)','item',1535000000*fl,'Báo giá Hồng Hà 27/08/2026; file tổng hợp tính 01 thang' if fl==1 and n==12 else 'Báo giá Hồng Hà 27/08/2026',how='Báo giá',det=('lift',fl,1535000000))]
tc,tb=elec('CT1.2')
CT12=[sysnode('Hệ thống điện',tc,tb),
 sysnode('Hệ thống điện nhẹ',simple(DN12,TH[11],DNL1),tb_with_ld(DN12,TH[33],lvl1=r'^HỆ THỐNG')),
 sysnode('Hệ thống cấp thoát nước',simple('CTN/CTN - TOA CT1.2.xlsm',TH[12],CTNL1),ctn_tb('CTN/CTN - TOA CT1.2.xlsm',TH[34])),
 sysnode('Hệ thống điều hòa không khí',simple('DHKK/DHKK - CT1.2.xlsx',TH[13],DHL1,DHL0),rename_dh(tb_nodes('DHKK/DHKK - CT1.2.xlsx',TBDH1,src='DHKK - CT1.2 - MS TBVT-TN'))),
 sysnode('Hệ thống tăng áp hút khói',simple('DHKK/TAHK - CT1.2.xlsx',TH[14],TAL1,DHL0),tb_nodes('DHKK/TAHK - CT1.2.xlsx',r'^I\.\d',src='TAHK - CT1.2 - MS TBVT-TN')),
 sysnode('Vật tư chống cháy lan',[N('Vật tư chống cháy lan (30.000 đ/m2 × 31.135 m2)','item',TH[15],'Như file tổng hợp',how='Suất')],None),
 sysnode('Hệ thống thang máy',None,lifts(4,1))]
CT2=[]
for t,r1,r2 in (('CT2.1',17,38),('CT2.2',18,39),('CT2.3',19,40)):
    tc,tb=elec(t); CT2.append(sysnode(f'Hệ thống điện {t}',tc,tb))
CT2.append(sysnode('Hệ thống điện nhẹ (CT2.1+2.2+2.3)',simple(DN2,TH[20],DNL1),tb_with_ld(DN2,TH[41],lvl1=r'^HỆ THỐNG')))
for t,r1,r2 in (('CT2.1',21,42),('CT2.2',22,43),('CT2.3',23,44)):
    k=f'CTN/CTN - TOA {t}.xlsm'; CT2.append(sysnode(f'Hệ thống cấp thoát nước {t}',simple(k,TH[r1],CTNL1),ctn_tb(k,TH[r2])))
CT2+= [sysnode('Hệ thống điều hòa không khí',simple('DHKK/DHKK - CT2.xlsx',TH[24],DHL1,DHL0),rename_dh(tb_nodes('DHKK/DHKK - CT2.xlsx',TBDH1,r'^PHẦN NGẦM$|^PHẦN THÂN$',src='DHKK - CT2 - MS TBVT-TN'))),
 sysnode('Hệ thống tăng áp hút khói',simple('DHKK/TAHK - CT2.xlsx',TH[25],TAL1,DHL0),tb_nodes('DHKK/TAHK - CT2.xlsx',r'^I\.\d',r'^PHẦN NGẦM$|^PHẦN THÂN$',src='TAHK - CT2 - MS TBVT-TN')),
 sysnode('Vật tư chống cháy lan',[N('Vật tư chống cháy lan (30.000 đ/m2 × 99.883 m2)','item',TH[26],'Như file tổng hợp',how='Suất')],None),
 sysnode('Hệ thống thang máy',None,lifts(12,1))]
CH=[sysnode('Hệ thống chiếu sáng ngoài nhà',simple('Ngoainha/2. XD Chieusang Ngoai nha 1.xlsm',TH[27],r'^Tuyến cáp trung thế|^CUNG CẤP VÀ LẮP ĐẶT|^CÁP ĐIỆN, ỐNG|^MÓNG CỘT ĐÈN'),None),
 sysnode('Trạm xử lý nước thải (CT1.2: 135 m3/ngđ; CT2: 3×145 m3/ngđ)',None,tb_nodes('CTN/TXLNT NOXH YEN SO.xlsm',r'^\d+$',src='TXLNT - MS TBVT-TN')),
 sysnode('Thẻ từ và camera thang máy',None,[N('Thẻ từ thang máy (20 bộ × 9.250.000)','item',185000000,'Như file tổng hợp',how='Báo giá'),N('Camera thang máy (20 bộ × 3.500.000)','item',70000000,'Như file tổng hợp',how='Báo giá')])]
# PCCC
def pccc(t):
    P=TG['PCCC_'+t]; g=P['gth']; th=P['thkp']
    def fv(lbl,col):
        for x in th:
            if str(x[1]).strip().startswith(lbl): return num(x[col])
    blocks=[]; cur=None; blk=[]
    for x in g:
        if x[0]=='H' and x[1].startswith('TỔNG HẠNG MỤC'): blocks.append(blk); blk=[]; cur=None; continue
        if x[0]=='H' and x[1].startswith(('TỔNG CÔNG','LÀM TRÒN','Tên công tác','0.0')): continue
        if x[0]=='H': cur=[x[1],[]]; blk.append(cur); continue
        if cur is None: cur=['Khác',[]]; blk.append(cur)
        cur[1].append(dict(k='I',stt=x[1],ma=x[2],ten=x[3],dvt=x[4],kl=x[5],v=x[6],dg=(x[6]/x[5] if num(x[5]) else None)))
    gxd=[num(x[7]) for x in th if str(x[1]).startswith('Chi phí xây dựng trước')]
    lt=[num(x[7]) for x in th if str(x[1]).startswith('Chi phí nhà tạm')]
    xdv,ldv=gxd[0],gxd[1]; ltx,ltl=lt[0]/1.1,lt[1]/1.1
    tot=sum(gsum(r) for _,r in blocks[0]); sc=xdv/tot
    src=f'05092026 NOXH Yen So {t}.xls'
    tc=[N(n,'item',gsum(r)*sc,src+' - Giá tổng hợp',det=('xd',r,sc,src)) for n,r in blocks[0]]
    tc.append(N('Chi phí nhà tạm để ở và điều hành thi công (quy trước thuế)','item',ltx,src+' - THKP hạng mục'))
    # TB
    tbrows=P['tb']; gs=[]; cur=None
    for x in tbrows[5:]:
        nm=str(x[1]).strip()
        if nm.startswith('TỔNG CỘNG'): break
        if not nm: continue
        if x[0]=='I' : continue
        if not str(x[2]).strip():
            cur=[nm,[]]; gs.append(cur); continue
        if x[0]=='II': cur=['Chi phí quản lý mua sắm thiết bị',[]]; gs.append(cur)
        cur[1].append(dict(stt=str(x[0]).replace('.0',''),ten=nm,dvt=x[2],kl=x[3],dg=x[4],tt=x[5],nguon=str(x[9]) if len(x)>9 else ''))
    tb=[N(n,'item',sum(num(i['tt']) or 0 for i in r),src+' - TH chi phí TB',det=('tb',r,1,src)) for n,r in gs]
    lsc=ldv/sum(gsum(r) for _,r in blocks[1])
    tb.append(N('Lắp đặt thiết bị PCCC','grp',ch=[N(n,'item',gsum(r)*lsc,src+' - Lắp đặt TB',det=('xd',r,lsc,src)) for n,r in blocks[1] if gsum(r)>0]+[N('Chi phí nhà tạm phần lắp đặt (quy trước thuế)','item',ltl,src)]))
    return sysnode('Hệ thống PCCC',tc,tb)
PC=[('I','NHÀ CT1.2',[pccc('CT1.2')]),('II','NHÀ CT2 (CT2.1+2.2+2.3)',[pccc('CT2')])]
TREE=[('A','CHI PHÍ HỆ THỐNG CƠ ĐIỆN','Gcđ',[('I','NHÀ CT1.2',CT12),('II','NHÀ CT2',CT2),('III','HẠ TẦNG NGOÀI NHÀ VÀ HẠNG MỤC CHUNG',CH)]),('B','CHI PHÍ HỆ THỐNG PCCC','Gpccc',PC)]
json.dump(TREE,open(S+'/tree.json','w'),ensure_ascii=False,default=str)
def tot(n): return n['val'] if not n['ch'] else sum(tot(c) for c in n['ch'])
for a,b,_,grps in TREE:
    print(a,b,f"{sum(tot(s) for _,_,ss in grps for s in ss):,.0f}")
    for g1,g2,ss in grps:
        print('  ',g1,g2,f"{sum(tot(s) for s in ss):,.0f}")
        for s in ss: print('      ',s['name'],' | '.join(f"{c['name'][:12]} {tot(c):,.0f}" for c in s['ch']))
