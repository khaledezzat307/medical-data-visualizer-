import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
from requests.utils import default_headers

plt.style.use('dark_background')
df = pd.read_csv('medical_examination.csv')
df['overweight'] = (df['weight'] / (df['height']*.01)**2)>25
df['overweight']=df['overweight'].replace([0,1],[False,True])
df['gluc'] = (df['gluc'] != 1)
df['gluc'] = df['gluc'].replace([True,False],[1,0])
df['cholesterol'] = df['cholesterol'] != 1
df['cholesterol']=df['cholesterol'].replace([True,False],[1,0])
def cat_plot():
    cols=['cholesterol', 'gluc', 'smoke', 'alco', 'active','overweight']
    df_melt=pd.melt(df,["cardio"],cols)
    grouped_df=df_melt.reset_index().groupby(['variable', 'cardio', 'value']).agg('count').rename(columns={'index':'total'}).reset_index()
    sns.catplot(x="variable",y="total",col="cardio",hue="value",data=grouped_df,kind="bar")
    plt.show()
def heat_plot():
    df_heat = df[(df['ap_lo'] <= df['ap_hi'])& (df['height'] >= df['height'].quantile(0.025))& (df['height'] <= df['height'].quantile(0.975))& (df['weight'] >= df['weight'].quantile(0.025))& (df['weight'] <= df['weight'].quantile(0.975))]
    corr=df_heat.corr()
    m = np.zeros_like(corr)
    m[np.triu_indices_from(m)] = True
    sns.heatmap(corr, mask=m,annot=True, fmt='.1f',center=0, vmin=-0.5, vmax=0.5)
    plt.show()

cat_plot()
heat_plot()


