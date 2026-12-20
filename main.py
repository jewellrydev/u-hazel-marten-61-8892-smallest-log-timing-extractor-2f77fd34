import glob,re
f=glob.glob('/input/*')[0]
s=sum(map(int,re.findall('took=(\\d+)ms',open(f).read())))
open('/output/'+f[7:-2]+'out','w').write(str(s))