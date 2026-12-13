import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');n=os.listdir(i)[0]
t=open(i+'/'+n).read().split()[1:];r=''
while t:
 R,C=map(int,t[:2]);w=C+1;g='#'.join(t[2:2+R])+'#'*w;t=t[2+R:]
 e=g.find('E');v=f={g.find('S')};d=0
 while f and e not in f:
  d+=1;f={x+y for x in f for y in(1,-1,w,-w)if g[x+y]!='#'}-v;v|=f
 r+=f'{d if e in f else-1}\n'
open(o+'/'+n[:-2]+'out','w').write(r)