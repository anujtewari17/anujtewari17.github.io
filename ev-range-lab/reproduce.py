"""Rebuild from the source extract. All comparisons use identical evaluation cases within each cohort."""
import numpy as np,pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import BayesianRidge

def prepare(d):
 d=d.copy().reset_index(drop=True)
 if not d.source_row.is_unique or d.source_row.isna().any():raise ValueError('IDs')
 for k in ['capacity_kWh','miles','year','mid_F']:
  if not np.isfinite(d[k]).all() or (k!='mid_F' and (d[k]<=0).any()):raise ValueError(k)
 if not d.epa_miles.dropna().between(1,1500).all():raise ValueError('rating')
 d['test_year']=pd.to_datetime(d.date).dt.year
 d['lag']=d.test_year-d.year
 d['used_label']=d.vehicle.str.contains(r'\bused\b',case=False)
 d['flag']=d.used_label|d.notes.str.contains(r'\bused\b',case=False,na=False)
 d['reported_mi']=pd.to_numeric(d.notes.str.extract(r'(?i)used (\d+)k miles',expand=False))*1000
 d['reported_soh']=pd.to_numeric(d.notes.str.extract(r'(\d+)% battery health',expand=False))
 d['primary']=d.lag.between(-1,0)&~d.flag&d.epa_miles.notna()
 return d

def run():
 d=prepare(pd.read_csv('flags.csv'))
 d[['source_row','vehicle','date','fold','lag','used_label','flag','reported_mi','reported_soh','primary','epa_miles']].to_csv('eligibility.csv',index=False)
 d=d.dropna(subset=['epa_miles']).reset_index(drop=True)
 X=np.column_stack([pd.get_dummies(d.group,dtype=float),(d.mid_F-70)/20,d.epa_miles/300,d.capacity_kWh/100,d.used_label.astype(float)])
 r=(d.miles/d.epa_miles).values
 def fit(a,b):
  assert len(a) and not np.intersect1d(a,b).size
  def boost(z):return GradientBoostingRegressor(n_estimators=40,max_depth=2,min_samples_leaf=6,learning_rate=.04,random_state=7).fit(z[a],r[a]).predict(z[b])
  return {'boost':boost(X),'pretest':boost(X[:,[0,1,2,3,5,6]]),'ridge':BayesianRidge().fit(X[a,:5],r[a]).predict(X[b,:5]),'scale':np.full(len(b),r[a].mean())}
 rows=[]
 for split in ['maker','future','both']:
  for g in (d.fold.unique() if split!='future' else ['future']):
   train=(d.fold!=g) if split!='future' else d.year.gt(0)
   test=~train if split!='future' else d.year.gt(0)
   if split!='maker':
    train=train&d.test_year.lt(2024)
    test=test&d.test_year.ge(2024)
   for cohort,mask in {'all':d.year.gt(0),'unflagged':~d.flag,'one_year':~d.flag&d.lag.between(-1,1),'recent':d.primary,'same_year':~d.flag&d.lag.eq(0),'MY24plus':~d.flag&d.year.ge(2024)}.items():
    b=np.flatnonzero(test&mask)
    if not len(b):continue
    a=np.flatnonzero(train&mask)
    if split!='future':assert set(d.fold[a]).isdisjoint(d.fold[b])
    if split!='maker':assert max(d.test_year[a])<min(d.test_year[b])
    for model,pred in fit(a,b).items():
     for i,h in zip(b,pred):
      rows.append([split,cohort,model,d.source_row[i],d.fold[i],d.date[i],len(a),d.miles[i],h*d.epa_miles[i]])
 v=pd.DataFrame(rows,columns='split cohort model id maker date train_n actual prediction'.split())
 key=['split','model','id']
 v=v.merge(v[v.cohort=='all'][key+['prediction']].rename(columns={'prediction':'full_prediction'}),on=key,validate='many_to_one')
 v['error']=100*(v.prediction/v.actual-1)
 v['ape']=abs(v.error)
 v['full_ape']=100*abs(v.full_prediction/v.actual-1)
 v['delta']=v.ape-v.full_ape
 v['absolute_miles']=abs(v.prediction-v.actual)
 v.to_csv('forecasts.csv',index=False)
 rng=np.random.default_rng(700)
 rows=[]
 for keys,w in v.groupby(['split','cohort','model']):
  x=w.groupby('maker').delta.agg(['sum','size']).values
  m=len(x)
  b=x[rng.integers(m,size=(20000,m))].sum(axis=1)
  loo=(w.delta.sum()-x[:,0])/(len(w)-x[:,1])
  rows.append([*keys,len(w),m,w.train_n.min(),w.full_ape.mean(),w.ape.mean(),w.delta.mean(),*np.quantile(b[:,0]/b[:,1],[.025,.975]),loo.min(),loo.max(),w.absolute_miles.mean(),w.error.mean(),w.ape.median(),w.ape.quantile(.9),w.ape.le(5).mean()*100])
 s=pd.DataFrame(rows,columns='split cohort model n groups min_train full_MAPE refit_MAPE change_pp low high omit_min omit_max MAE bias median p90 within5'.split())
 s.to_csv('scores.csv',index=False)
 print(s.query('cohort=="recent" or (model=="boost" and split=="maker")').round(3).to_string(index=False))
 print(d[d.primary].fold.value_counts())
if __name__=='__main__':run()
