import sys,zipfile,tempfile,hashlib
from pathlib import Path
from tableauhyperapi import HyperProcess,Telemetry,Connection
import pandas as pd
with zipfile.ZipFile(sys.argv[1]) as z:
 data=z.read(next(f for f in z.namelist() if f.endswith('.hyper')))
if hashlib.sha256(data).hexdigest()!='0dee01678f932a8f7dc4ae038da07e5e0deb7e1b6640492f53f5975c3396e734':
 raise ValueError('Upstream snapshot changed. Use original workbook for replication.')
with tempfile.TemporaryDirectory() as folder:
 f=Path(folder)/'snapshot.hyper'
 f.write_bytes(data)
 with HyperProcess(Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU) as h,Connection(h.endpoint,str(f)) as c:
  t=c.catalog.get_table_names('Extract')[0]
  d=pd.DataFrame(c.execute_list_query(f'select * from {t}')).iloc[:,:12]
d.columns='year vehicle date temp_F tires miles mi_per_kWh capacity_kWh epa_miles wltp_miles notes group'.split()
d['source_row']=d.index+1
d['mid_F']=d.temp_F.str.split('-',expand=True).astype(float).mean(axis=1)
d['fold']=d.vehicle.str.split().str[1].replace({'Chevrolet':'GM','Hummer':'GM','Hyundai':'HMG','Genesis':'HMG','Kia':'HMG','Audi':'VW','Volkswagen':'VW','Porsche':'VW','Volvo':'Geely','Polestar':'Geely','Lexus':'Toyota'})
d.to_csv('flags.csv',index=False)
