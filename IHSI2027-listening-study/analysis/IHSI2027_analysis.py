import pandas as pd,numpy as np
from scipy.stats import ttest_rel, wilcoxon, friedmanchisquare, t as tdist
from statsmodels.stats.multitest import multipletests
import argparse
from pathlib import Path
parser = argparse.ArgumentParser()
parser.add_argument('input_csv', type=Path)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
d = pd.read_csv(args.input_csv)
metrics=['naturalness','melody_fit','preference_match'];pairs=[('baseline','human'),('guided','baseline'),('guided','human')]
participant=d.groupby('participant_id').agg(fraction=('played_fraction','mean'),duration=('play_seconds','sum'),start=('started_at','first'),end=('completed_at','first'),pref=('preference','first'))
participant['elapsed']=(pd.to_datetime(participant.end)-pd.to_datetime(participant.start)).dt.total_seconds()
print('duration',participant.elapsed.describe(), 'play',participant.duration.describe(),'fraction',participant.fraction.describe());print('pref',participant.pref.value_counts())
rows=[]
for metric in metrics:
 a=d.pivot_table(index='participant_id',columns='condition',values=metric,aggfunc='mean')
 print('\n',metric,'means',a.mean().round(4).to_dict(),'friedman',friedmanchisquare(a.human,a.baseline,a.guided))
 for x,y in pairs:
  dif=a[x]-a[y];t=ttest_rel(a[x],a[y]);w=wilcoxon(dif);ci=tdist.interval(.95,len(dif)-1,loc=dif.mean(),scale=dif.std(ddof=1)/np.sqrt(len(dif)))
  rows.append(dict(metric=metric,comparison=f'{x} - {y}',n=len(dif),mean_diff=dif.mean(),ci_low=ci[0],ci_high=ci[1],cohen_dz=dif.mean()/dif.std(ddof=1),t=t.statistic,p=t.pvalue,wilcoxon_p=w.pvalue))
r=pd.DataFrame(rows);r['holm_p']=multipletests(r.p,method='holm')[1];r['holm_within_metric']=r.groupby('metric').p.transform(lambda x:multipletests(x,method='holm')[1]);print('\nPAIRWISE\n',r.to_string(index=False,float_format=lambda x:f'{x:.5g}'))
for threshold in [0.8,0.5]:
 ids=participant.index[participant.fraction>=threshold];print('\nSUBSET',threshold,len(ids))
 for metric in metrics:
  a=d[d.participant_id.isin(ids)].pivot_table(index='participant_id',columns='condition',values=metric,aggfunc='mean');print(metric, a.mean().round(3).to_dict(),'guided-baseline',round((a.guided-a.baseline).mean(),3),'p',ttest_rel(a.guided,a.baseline).pvalue)
print('\nCLIP MEANS');print(d.pivot_table(index='clip_id',columns='condition',values='naturalness').round(3))
print('\nPOSITION');print(d.groupby(['condition','blind_label']).preference_match.agg(['mean','count']).round(3))
print('\nPreference groups');print(d.groupby(['preference','condition']).preference_match.mean().unstack().round(3))
args.output.parent.mkdir(parents=True, exist_ok=True)
r.to_csv(args.output,index=False)
