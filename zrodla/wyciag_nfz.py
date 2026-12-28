"""Wyciąga z pliku lekarz_NFZ.xlsx (paczka kadra_NFZ.zip z BASiW) liczby lekarzy
według dziedziny, roku i województwa.
Uruchom: python wyciag_nfz.py lekarz_NFZ.xlsx wynik.csv
Bierze wiersze, w których wiek, rodzaj świadczeń, specjalność komórki i powiat to "Razem".
Pomija dziedzinę "Razem", która w źródle występuje dwa razy z różnymi wartościami.
"""
import zipfile,re,csv,sys,html
from multiprocessing import Pool
D=''
RC=re.compile(rb'<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)',re.S);V=re.compile(rb'<v>(.*?)</v>|<t[^>]*>(.*?)</t>',re.S)
def ss(z):
    if 'xl/sharedStrings.xml' not in z.namelist(): return []
    x=z.read('xl/sharedStrings.xml').decode()
    return [html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>',s,re.S))) for s in re.findall(r'<si>(.*?)</si>',x,re.S)]
def job(a):
    f,sheet=a;z=zipfile.ZipFile(D+f);S=ss(z);R={str(i).encode() for i,s in enumerate(S) if s=='Razem'}
    out=[];n=0
    def row(b):
        c={}
        for k,at,body in RC.findall(b):
            m=V.search(body or b'')
            if not m:continue
            v=m[1] if m[1] is not None else m[2]
            c[k.decode()]=S[int(v)] if b't="s"' in at else html.unescape(v.decode())
        return c
    pat=[b'<v>'+r+b'</v>' for r in R]
    with z.open(sheet) as h:
        buf=b''
        while 1:
            d=h.read(1<<22)
            if not d:break
            p=(buf+d).split(b'</row>');buf=p.pop()
            for b in p:
                n+=1
                if pat and sum(b.count(q) for q in pat)<4 and n>1: continue
                c=row(b)
                if n==1: hdr=c;continue
                if c.get('C')==c.get('E')==c.get('F')==c.get('H')=='Razem': out.append([c['A'],c.get('D'),c['G'],float(c['I']),float(c.get('J') or 0)])
    return f,sheet,n,out
if __name__=='__main__':
    f,cel=sys.argv[1:3]
    with Pool(2) as p: wyn=p.map(job,[(f,f'xl/worksheets/sheet{i}.xml') for i in range(1,15)],chunksize=1)
    D2={(d,int(y),'Polska' if g=='Razem' else g):int(c) for _,_,_,o in wyn for y,d,g,c,p in o if d!='Razem'}
    REG=['Polska','dolnośląskie','kujawsko-pomorskie','lubelskie','lubuskie','łódzkie','małopolskie','mazowieckie','opolskie','podkarpackie','podlaskie','pomorskie','śląskie','świętokrzyskie','warmińsko-mazurskie','wielkopolskie','zachodniopomorskie']
    with open(cel,'w',encoding='utf-8-sig',newline='') as h:
        w=csv.writer(h);w.writerow(['dziedzina','rok','obszar','liczba_lekarzy'])
        for d in sorted({k[0] for k in D2}):
            for y in range(2019,2026):
                for g in REG: w.writerow([d,y,g,D2.get((d,y,g),0)])
