import pandas as pd,numpy as np
from intake import classify,fields
from reproduce import prepare
x=prepare(pd.read_csv('flags.csv'))
assert [len(x),x.flag.sum(),x.primary.sum(),x.reported_mi.count(),x.reported_soh.count()]==[82,7,65,5,1]
d=pd.read_csv('forecasts.csv')
assert not d.duplicated(['split','cohort','model','id']).any()
y=d.query("split=='maker' and cohort=='recent' and model=='boost'")
assert set(y.id)==set(x.source_row[x.primary])
np.testing.assert_allclose([y.full_ape.mean(),y.ape.mean()],[7.874,7.913],atol=.001)
assert len(d.query("split=='both' and cohort=='recent' and model=='pretest'"))==29
assert d.query("split!='maker'").date.ge('2024').all()
for k,v in d.groupby(['split','cohort','model']):
 assert np.isfinite(v.prediction).all() and (v.prediction>0).all()
assert len(pd.read_csv('scores.csv'))==72
z=pd.DataFrame([[1,'EV','2025-01-01',4999,'photo',98,'log','BMS','original',4999]],columns=fields)
assert classify(z).condition_screen[0]=='review evidence'
assert classify(z.assign(soh_method='')).condition_screen[0]=='unknown'
assert classify(z.assign(odometer_mi=5000)).condition_screen[0]=='outside thresholds'
assert classify(z.assign(pack_status='replacement')).condition_screen[0]=='replacement'
for bad in [pd.concat([z,z]),z.assign(soh_pct=-1),z.assign(pack_miles=8000)]:
 try: classify(bad)
 except ValueError:continue
 raise AssertionError()
large=pd.concat([z]*1).loc[[0]*100000].reset_index(drop=True)
large.drive_id=np.arange(100000)
assert len(classify(large))==100000
print('PASS: cohort, forecasts, 72 comparisons, thresholds, invalid data and 100,000 synthetic intake records')
