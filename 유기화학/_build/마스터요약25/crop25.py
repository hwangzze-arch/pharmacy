import pymupdf as m, re, io
from PIL import Image, ImageOps
B='/home/user/pharmacy/유기화학/'
OUT=B+"_build/마스터요약25/img/"
T=m.open(B+'맥머리 유기화학 10판 원서 25장.pdf')
AK=m.open(B+'맥머리 유기화학 10판 원서 25장 정답.pdf')
SS=m.open(B+'OrganicChemistry10e-SSM-Ch25.pdf')
def seg(doc,pg,y0,y1,x0,x1,z):
    pix=doc[pg-1].get_pixmap(matrix=m.Matrix(z,z),clip=m.Rect(x0,y0,x1,y1))
    return Image.open(io.BytesIO(pix.tobytes('png'))).convert('RGB')
def trim(im,pad=8):
    g=ImageOps.invert(im.convert('L')).point(lambda v:255 if v>30 else 0); bb=g.getbbox()
    return im.crop((max(0,bb[0]-pad),max(0,bb[1]-pad),min(im.width,bb[2]+pad),min(im.height,bb[3]+pad))) if bb else im
def save(name,segs,z=3.2):
    ims=[trim(seg(*s,z)) for s in segs if s[3]-s[2]>4]
    W=max(i.width for i in ims); H=sum(i.height for i in ims); out=Image.new('RGB',(W,H),'white'); y=0
    for i in ims: out.paste(i,(0,y)); y+=i.height
    out.save(OUT+name+'.jpg',quality=90)
P={2:[(5,686,750),(6,55,110)],3:[(6,116,186)],4:[(6,195,300)],5:[(6,307,428)],6:[(7,469,585)],7:[(7,590,628)],
 8:[(11,316,344)],9:[(11,349,376)],10:[(11,380,492)],11:[(14,470,498)],12:[(14,502,530)],13:[(14,534,575)],14:[(14,579,607)],
 15:[(14,611,640),(15,55,168)],16:[(15,665,695)],17:[(18,675,702)],18:[(18,708,736)],19:[(20,162,190)],20:[(20,194,222)],
 21:[(20,655,682)],22:[(20,686,713)],23:[(21,334,362)]}
for n,s in P.items(): save(f'tp{n:02d}',[(T,)+x+(70,545) for x in s])
WE={1:([(5,213,316)],[(5,316,578)]),2:([(10,226,282)],[(10,282,500)]),3:([(10,504,645)],[(10,645,705),(11,55,302)]),
    4:([(13,547,605)],[(13,605,690),(14,55,197)]),5:([(14,219,276)],[(14,276,458)])}
for n,(q,sol) in WE.items():
    save(f'we{n}q',[(T,)+x+(70,545) for x in q]); save(f'we{n}s',[(T,)+x+(70,545) for x in sol])
lab=[]
for i in range(len(AK)):
    for bl in AK[i].get_text('dict')['blocks']:
        for l in bl.get('lines',[]):
            for s in l['spans']:
                if s['text'].strip() in('PROBLEM','Chapter 25','Chapter 26'): lab.append((i+1,round(s['bbox'][1]),s['text'].strip()))
lab=sorted(set(lab))
i0=[k for k,x in enumerate(lab) if x[2]=='Chapter 25'][0]; i1=[k for k,x in enumerate(lab) if x[2]=='Chapter 26'][0]
st=[(p,y) for p,y,t in lab[i0+1:i1+1]]
print('AK problems',len(st)-1)
for k in range(len(st)-1):
    (p0,y0),(p1,y1)=st[k],st[k+1]
    segs=[(AK,p0,y0,y1-1)] if p0==p1 else [(AK,p0,y0,750),(AK,p1,52,y1-1)]
    save(f'ta{k+1:02d}',[s+(70,545) for s in segs])
ss=[]
for i,p in enumerate(SS):
    for b in p.get_text('blocks'):
        mm=re.match(r'^25\.(\d+)\b',b[4].strip())
        if mm and b[0]<100: ss.append((int(mm.group(1)),i+1,b[1]))
ss=sorted(set(ss),key=lambda x:(x[1],x[2]))
for k,(n,pg,y) in enumerate(ss):
    if n not in P or k+1>=len(ss): continue
    nn,pg1,y1=ss[k+1]
    segs=[(SS,pg,y-2,y1-2)] if pg==pg1 else [(SS,pg,y-2,720)]+[(SS,q,40,720) for q in range(pg+1,pg1)]+[(SS,pg1,40,y1-2)]
    save(f'ss{n:02d}',[s+(40,575) for s in segs])
print('ok')
