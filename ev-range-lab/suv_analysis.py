"""Compare configurations from the accompanying 75 mph sample."""
from pathlib import Path
import pandas as pd,numpy as np
d=pd.read_csv(Path(__file__).with_name('suv75.csv'))
assert len(d)==44 and d.vehicle.is_unique and d.GM.sum()==9
d['gap']=100*(d.mi/d.rated-1)
rng=np.random.default_rng(75)
def resample(x):
 v=x.groupby('family').gap.agg(['sum','size']).values
 a=v[rng.integers(len(v),size=(50000,len(v)))].sum(axis=1)
 return a[:,0]/a[:,1]
for name,x in [('all',d),('270–320',d[d.rated.between(270,320)]),('without Bolt, ZDX, Prologue',d[~d.vehicle.str.contains('Bolt|ZDX|Prologue')]),('without BMW and Mercedes',d[~d.vehicle.str.contains('BMW|Mercedes')])]:
 print(name,x.groupby('GM').gap.agg(['size','mean','median']).round(2))
print(d.groupby(['GM','family']).gap.mean().groupby(level=0).agg(['size','mean']))
print(np.percentile(resample(d[d.GM])-resample(d[~d.GM]),[2.5,97.5]))
print(d.groupby('GM')[['mi','rated']].mean())
