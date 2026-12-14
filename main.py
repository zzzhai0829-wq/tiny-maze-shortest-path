import os;g=os.getenv;i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0];t=open(i+'/'+f).read().split()[1:];a=''
while t:
 r=int(t[0])+2;s=t[2:r];t=t[r:];w=len(s[0])+1;s='#'*w+'#'.join(s)+'#'*w;q={s.index('S')};e=s.index('E');v={*q};d=0
 while q and e not in q:d+=1;q={p+x for p in q for x in(1,-1,w,-w)if s[p+x]!='#'}-v;v|=q
 a+=str(d*(e in q)or-1)+'\n'
open(o+'/'+f[:-3]+'.out','w').write(a)