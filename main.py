import os,re
n=os.listdir('/input')[0]
os.makedirs('/output',exist_ok=True)
open('/output/'+n[:-2]+'out','w').write(str(sum(map(int,re.findall(rb'took=(\d+)ms',open('/input/'+n,'rb').read())))))
