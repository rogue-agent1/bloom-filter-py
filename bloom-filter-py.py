#!/usr/bin/env python3
"""Bloom filter — probabilistic set membership."""
import sys,hashlib,math

class BloomFilter:
    def __init__(self,n=1000,fp_rate=0.01):
        self.m=int(-n*math.log(fp_rate)/(math.log(2)**2))
        self.k=int(self.m/n*math.log(2))
        self.bits=[False]*self.m;self.count=0
    def _hashes(self,item):
        h1=int(hashlib.md5(str(item).encode()).hexdigest(),16)
        h2=int(hashlib.sha1(str(item).encode()).hexdigest(),16)
        return[(h1+i*h2)%self.m for i in range(self.k)]
    def add(self,item):
        for h in self._hashes(item):self.bits[h]=True
        self.count+=1
    def __contains__(self,item):return all(self.bits[h] for h in self._hashes(item))
    def fp_rate(self):return(1-math.exp(-self.k*self.count/self.m))**self.k

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        bf=BloomFilter(100,0.01)
        for i in range(100):bf.add(f"item{i}")
        assert all(f"item{i}" in bf for i in range(100))
        fps=sum(1 for i in range(1000) if f"missing{i}" in bf)
        assert fps<50,f"Too many false positives: {fps}"  # should be ~1%
        assert bf.count==100
        print("All tests passed!")
    else:
        bf=BloomFilter(1000)
        for i in range(1000):bf.add(i)
        fps=sum(1 for i in range(1000,2000) if i in bf)
        print(f"Bloom filter: m={bf.m}, k={bf.k}, FP={fps}/1000 ({fps/10:.1f}%)")
if __name__=="__main__":main()
