from os import*;del open
i=getenv('MAKEFUN_INPUT_DIR','/input')
f=listdir(i)[0]
a=open(i+'/'+f).read().split()[1:]
o=''
while a:
 w=int(a[1])+1;r=int(a[0])
 g='#'.join(a[2:2+r])+'#'*w;a=a[2+r:]
 e=g.index('E');q=v={g.index('S')};d=0
 while q and e not in q:
  q,v={y for x in q for y in(x+1,x-1,x+w,x-w)if g[y]!='#'}-v,q;d+=1
 o+=f'{d if e in q else-1}\n'
open(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)