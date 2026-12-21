from re import*
from os import listdir
f=listdir('/input')[0]
print(sum(map(int,findall(r'took=(\d+)ms',open('/input/'+f).read()))),file=open(f'/output/{f[:-2]}out','w'))
