"""Validate prospective measurements, separating unknowns and replaced packs."""
import pandas as pd, numpy as np,sys
fields='drive_id vehicle date odometer_mi odometer_evidence soh_pct soh_evidence soh_method pack_status pack_miles'.split()
def classify(d):
 if set(d.columns)!=set(fields): raise ValueError('Use supplied columns')
 d=d.copy()
 for c in fields:
  if c not in ('odometer_mi','soh_pct','pack_miles'):d[c]=d[c].fillna('').astype(str).str.strip()
 if not d.drive_id.is_unique or (d[['drive_id','vehicle','date']]=='').any().any():raise ValueError('Duplicate or incomplete ID')
 pd.to_datetime(d.date,format='%Y-%m-%d',errors='raise')
 for k,h in [('odometer_mi',1e7),('soh_pct',120),('pack_miles',1e7)]:
  d[k]=pd.to_numeric(d[k],errors='raise')
  if (d[k].notna() & ~d[k].between(0,h)).any():raise ValueError(k)
 if (~d.pack_status.isin(['original','replacement','unknown'])).any() or (d.pack_miles>d.odometer_mi).any():raise ValueError('pack')
 km=d.odometer_mi.notna()&d.odometer_evidence.ne('')
 health=d.soh_pct.notna()&d.soh_evidence.ne('')&d.soh_method.ne('')
 d['mileage_band']=np.select([~km,d.odometer_mi<5000,d.odometer_mi<=30000],['unknown','under 5000','5000 to 30000'],'over 30000')
 d['condition_screen']=np.select([d.pack_status.eq('replacement'),~km|~health|d.pack_status.eq('unknown'),(d.odometer_mi<5000)&(d.soh_pct>=98)],['replacement','unknown','review evidence'],'outside thresholds')
 return d
if __name__=='__main__':classify(pd.read_csv(sys.argv[1],dtype={'drive_id':str})).to_csv(sys.argv[2],index=False,mode='x')
