from re import findall as F
from os import listdir as L
f=L('/input')[0]
open('/output/'+f[:-2]+'out','w').write(str(sum(map(int,F(r'took=(\d+)ms',open('/input/'+f).read())))))
