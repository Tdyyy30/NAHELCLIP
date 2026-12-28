"""Two short original foley gestures, no third-party audio or music."""
from pathlib import Path
import wave, numpy as np
from scipy.signal import butter,sosfilt
D=Path(__file__).resolve().parent;sr=48000; rng=np.random.default_rng(8021)
def signal(seconds):return np.arange(round(seconds*sr))/sr
def burst(t,start,damp,low,high):
 n=np.maximum(t-start,0);w=sosfilt(butter(2,[low,high],btype='bandpass',fs=sr,output='sos'),rng.normal(size=len(t)))
 return w*np.exp(-n/damp)*(1-np.exp(-n/.00065))*(t>=start)
def mode(t,start,amp,freq,decay):
 q=np.maximum(0,t-start);return amp*np.sin(2*np.pi*q*freq)*np.exp(-q/decay)*(1-np.exp(-q/.001))*(t>=start)
def file(name,s):
 s-=s.mean();s/=max(abs(s));s*=.86;s[-int(.008*sr):]*=np.linspace(1,0,int(.008*sr));s[:int(.002*sr)]*=np.linspace(0,1,int(.002*sr))
 with wave.open(str(D/name),'wb') as f:f.setparams((1,2,sr,0,'NONE','not compressed'));f.writeframes((s*32767).astype('<i2').tobytes())
 print(name,len(s)/sr)
t=signal(.38);s=burst(t,.010,.009,630,4200)*1.65+mode(t,.01,.32,432,.018)
for i,(st,f,a,decay) in enumerate([(.067,2075,.44,.039),(.069,3007,.21,.050),(.072,1061,.28,.047),(.078,497,.12,.035)]):s+=mode(t,st,a,f,decay)
for st,a in [(0.058,.43),(.147,.26),(.159,.22),(.181,.11)]:s+=burst(t,st,.012,1400,7150)*a
file('kasir-cekrek.wav',s)
t=signal(.31);q=np.maximum(t-.012,0);s=burst(t,.01,.011,740,3370)*.91 + .70*np.sin(2*np.pi*(129*q+72*.036*(1-np.exp(-q/.036))))*np.exp(-q/.052)*(1-np.exp(-q/.0025))*(t>=.012) +mode(t,.013,.43,574,.035)+mode(t,.014,.19,892,.020)+burst(t,.061,.013,150,1050)*.14
file('bonk-kayu.wav',s)
