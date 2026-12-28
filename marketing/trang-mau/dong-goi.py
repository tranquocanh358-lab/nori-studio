# Gói trang để đưa lên web: python dong-goi.py <thư mục ra>. Ra tram-0d/ và mau/<tên>/, chỉ chép file trang có dùng.
import re,sys,shutil,pathlib as P
D=P.Path(__file__).parent;ra=P.Path(sys.argv[1]);T=0
for ten,dich in[('ladipage','tram-0d')]+[(m,'mau/'+m)for m in('banh-chung','gia-von','don-nha','qua-tet')]:
    s=(D/ten/'index.html').read_text()
    if ten=='ladipage':
        s,n=re.subn(r'\s*<meta name="robots" content="noindex"[^>]*>','',s);assert n==1
        s=re.sub(r'\.\./(banh-chung|gia-von|don-nha|qua-tet)/',r'../mau/\1/',s)
    s=re.sub(r'https://raw\.githubusercontent\.com/[^"\')]*/'+ten+'/','',s);o=ra/dich;o.mkdir(parents=True,exist_ok=True);(o/'index.html').write_text(s);t=0;ds=[]
    for f in sorted((D/ten).iterdir()):
        if f.is_file()and f.name!='index.html'and f.name in s:shutil.copy(f,o/f.name);t+=f.stat().st_size;ds.append(f.name)
    print(dich,round(t/1024),'KB',ds)
