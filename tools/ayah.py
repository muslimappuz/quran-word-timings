# Word timings for Quran recitations (EveryAyah per-ayah files or full-surah files), app timings format.
# Also detects breath repeats (reciter restarts a few words back): those words get a second segment.
# usage: python3 ayah.py <everyayah_folder|id> <surahs: 1-3,5> <out.json>   (FULL=<base_url/> for full-surah files, QTEXT=<quran json>)
import unicodedata,json,os,sys,subprocess,time,torch,math
import torchaudio.functional as TAF
from ctc_forced_aligner import load_audio,load_alignment_model,generate_emissions,preprocess_text,get_alignments,get_spans,postprocess_results
MK=lambda x:all(unicodedata.category(c) in('Mn','Mc','Me','Po','So') or 0x6D6<=ord(c)<=0x6ED for c in x)
Q=json.load(open(os.environ.get('QTEXT','al/q.json'),encoding='utf-8'))
DIR,SS,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
SUR=[];[SUR.extend(range(int(p.split('-')[0]),int(p.split('-')[-1])+1)) for p in SS.split(',')]
model,tok=load_alignment_model("cpu",dtype=torch.float32)
VOC={k.lower():v for k,v in tok.get_vocab().items()};BLANK=VOC.get("<blank>",tok.pad_token_id)
LAM=float(os.environ.get('LAM','8'));MINSIL=float(os.environ.get('MINSIL','0.25'));DB=float(os.environ.get('DB','30'))
out={};os.makedirs('w',exist_ok=True);NREP=[];NSIL=[]
# FULL=<taban_url/>: ayet dosyasi yerine tam sure dosyasi (NNN.mp3); ayet sinirlari da cikarilir -> out['~s']
FULL=os.environ.get('FULL','');TRIM=float(os.environ['TRIM']) if os.environ.get('TRIM') else None;BSM=[x for x in Q[0][0].split(' ') if not MK(x)]
def dur(f):return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip())
def ids(toks):return [VOC[c] for c in " ".join(toks).split(" ") if c in VOC]
def score(em,toks):
  t=ids(toks)
  if not t or len(t)>=em.shape[0]:return -1e9
  try:
    _,sc=TAF.forced_align(em.unsqueeze(0).float(),torch.tensor([t],dtype=torch.int32),blank=BLANK)
    return float(sc.sum())
  except Exception:return -1e9
def words_in(em,toks,wds,stride,off):
  seg,sc,blank=get_alignments(em,toks,tok);sp=get_spans(toks,seg,blank)
  return [(round((w['start'])*1000+off),round((w['end'])*1000+off)) for w in postprocess_results(wds,sp,stride,sc)]

def windowed(em,stride,TW,TX,maxw=int(os.environ.get('WMAX','400'))):
  # uzun ses: kelimeleri gruplara bol, her grubu onceki grubun bittigi yerden baslayan pencerede hizala
  fs=stride/1000.0;NF=em.shape[0];nch=[max(1,len(t.replace(' ',''))) for t in TW];tot=sum(nch);rate=NF/tot
  out=[];i=0;f0=0
  while i<len(TW):
    j=min(len(TW),i+maxw);need=sum(nch[i:j])*rate
    f1=NF if j==len(TW) else min(NF,int(f0+need*1.6+60/fs))
    toks=['<star>']+TW[i:j]+(['<star>'] if j<len(TW) else []);txt=['<star>']+TX[i:j]+(['<star>'] if j<len(TW) else [])
    nt=sum(len(t.split(' ')) for t in toks)+sum(nch[i:j])
    # pencere jeton sayisindan kisa kalirsa (onceki pencere ileri kaydi) geriye genislet
    if f1-f0<nt*2:f0=max(0,f1-int(max(nt*2,need*1.3)))
    seg,sc,blank=get_alignments(em[f0:f1],toks,tok);sp=get_spans(toks,seg,blank)
    ws=[w for w in postprocess_results(txt,sp,stride,sc) if w['text']!='<star>']
    for w in ws:w['start']+=f0*fs;w['end']+=f0*fs
    out+=ws;f0=max(f0,int(ws[-1]['end']/fs)-int(2/fs));i=j
  return out

def proc(s):
  t0=time.time();n=len(Q[s-1]);files=[]
  if FULL:
    f='w/full.mp3';used=None
    # FULL birden fazla adres olabilir (a|b|c): ana kayit inmezse yedek kayitlar denenir
    for base in FULL.split('|'):
      for k in range(3):
        if subprocess.run(['curl','-sfL','-A','Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/131 Mobile Safari/537.36','--connect-timeout','20','--max-time','900','--retry','3','--retry-all-errors','-o',f,base+'%03d.mp3'%s]).returncode==0 and os.path.getsize(f)>5000:used=base;break
        time.sleep(10*(k+1))
      if used:break
    if not used:
      print('INDIRILEMEDI',s,flush=True);return
    if used!=FULL.split('|')[0]:print('YEDEK',s,used,flush=True);out.setdefault('~u',{})[str(s)]=used
    subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ar','16000','-ac','1','w/s.wav']);offs=None
    # bazi dosyalarda ID3/kapak yuzunden ffmpeg bicimi yanlis taniyor (or. vvc): mp3 olarak zorla
    if not os.path.exists('w/s.wav') or os.path.getsize('w/s.wav')<10000:subprocess.run(['ffmpeg','-y','-v','error','-f','mp3','-i',f,'-vn','-ar','16000','-ac','1','w/s.wav'])
  for a in (range(1,n+1) if not FULL else []):
    f='w/%03d%03d.mp3'%(s,a)
    for k in range(3):
      if subprocess.run(['curl','-sfL','--connect-timeout','20','--max-time','60','--retry','2','--retry-all-errors','-o',f,'https://everyayah.com/data/%s/%03d%03d.mp3'%(DIR,s,a+AOFF)]).returncode==0 and os.path.getsize(f)>500:break
      time.sleep(10*(k+1))
    files.append(f)
  if not FULL:
   if not all(os.path.exists(f) for f in files):print('INDIRILEMEDI',s,flush=True);return
   offs=[];t=0.0;lst=open('w/l.txt','w')
   for k,f in enumerate(files):
    wv='w/a%03d.wav'%(k+1);subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-ar','16000','-ac','1',wv])
    offs.append(t);t+=dur(wv);lst.write("file '%s'\n"%os.path.abspath(wv))
   offs.append(t)
   lst.close();subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','w/l.txt','-c','copy','w/s.wav'])
  audio=load_audio('w/s.wav',model.dtype,model.device)
  em,stride=generate_emissions(model,audio,batch_size=4)
  # bazi ses uzunluklarinda emisyon bos donuyor (pencereleme sinir durumu): sona kisa sessizlik ekleyip tekrar
  for pad in (8000,24000,40000):
    if em.shape[0]>=audio.shape[0]/16000/0.03:break
    print('BOS_EMISYON',s,audio.shape[0],em.shape[0],'pad',pad,flush=True)
    audio=torch.cat([audio,torch.zeros(pad,dtype=audio.dtype,device=audio.device)]);em,stride=generate_emissions(model,audio,batch_size=4)
  fs=stride/1000.0;NF=em.shape[0];hop=int(round(16000*fs))
  x=audio[:NF*hop].reshape(-1,hop) if audio.shape[0]>=NF*hop else torch.nn.functional.pad(audio,(0,NF*hop-audio.shape[0])).reshape(-1,hop)
  rms=20*torch.log10(x.pow(2).mean(1).sqrt()+1e-7)
  words=[];vi=[];TW=[]
  if FULL and s not in(1,9):words+=BSM;vi+=[(-1,j) for j in range(len(BSM))]
  for a in range(n):
    ws=[w for w in Q[s-1][a].split(' ') if not MK(w)];words+=ws;vi+=[(a,j) for j in range(len(ws))]
  ts,txs=preprocess_text(' '.join(words),romanize=True,language="ara",star_frequency="edges")
  TW=[x for x in ts if x!='<star>'];TX=[x for x in txs if x!='<star>']
  try:
    seg,sc,blank=get_alignments(em,ts,tok);sp=get_spans(ts,seg,blank);wt=[w for w in postprocess_results(txs,sp,stride,sc) if w['text']!='<star>']
  except Exception as ex:
    print('PARCALI',s,repr(ex)[:80],'kare',em.shape[0],'jeton',len(ts),flush=True);wt=windowed(em,stride,TW,TX)
  if len(wt)!=len(words) or len(TW)!=len(words):print('UYUSMAZLIK',s,len(wt),len(TW),len(words),flush=True);return
  RATE=sorted((w['end']-w['start'])/max(1,len(TW[i].split(' '))) for i,w in enumerate(wt))[len(wt)//2];LONG=[0]
  k0=len([1 for v in vi if v[0]<0])
  if FULL:
    t=audio.shape[0]/16000.0;offs=[]
    for a in range(n):
      gi=next(i for i,v in enumerate(vi) if v[0]==a)
      st=wt[gi]['start']-0.25
      if gi>0:st=max(st,wt[gi-1]['end'])
      offs.append(max(0.0,st) if a>0 or gi>0 else max(0.0,st))
    offs.append(t)
    out.setdefault('~s',{})[str(s)]=[[round(offs[a]*1000),round(offs[a+1]*1000)] for a in range(n)]
  for a in range(n):
    m=len([1 for v in vi if v[0]==a]);G=list(range(k0,k0+m));k0+=m
    f0,f1=int(offs[a]/fs),min(NF,int(offs[a+1]/fs))
    r=rms[f0:f1];segs=None
    if m>=3 and f1-f0>50:
      thr=float(torch.quantile(r,0.95))-DB;sil=(r<thr).tolist()
      sp_=[i for i,v in enumerate(sil) if not v]
      runs=[];i=sp_[0] if sp_ else 0;last=sp_[-1] if sp_ else 0
      while i<last:
        if sil[i]:
          j=i
          while j<last and sil[j]:j+=1
          if (j-i)*fs>=MINSIL:runs.append((i,j))
          i=j
        else:i+=1
      cs=[(u+v)//2 for u,v in runs]
      for q,g in enumerate(G[:-1]):
        d=wt[g]['end']-wt[g]['start'];nt=len(TW[g].split(' '))
        if d>RATE*nt*2.5+0.7:
          u=int((wt[g]['start']-offs[a])/fs);v=int((wt[g]['end']-offs[a])/fs);u2=u+(v-u)//4;v2=v-(v-u)//4
          v2=min(v2,len(r)-1);u2=max(0,u2)
          if v2-u2>3:
            sm=torch.nn.functional.avg_pool1d(r[None,None,:],9,1,4)[0,0]
            c=u2+int(torch.argmin(sm[u2:v2]))
            if all(abs(c-z)>15 for z in cs):cs.append(c);LONG[0]+=1
      cs=sorted(z for z in cs if 10<z<f1-f0-10)
      if cs:
        runs=cs
        cuts=[0]+cs+[f1-f0]
        C=len(cuts)-1
        # global hizalamaya gore her parcanin son kelimesi (tahmin)
        est=[]
        for c in range(C):
          tb=(f0+cuts[c+1])*fs;e=0
          for q,g in enumerate(G):
            if wt[g]['start']<tb:e=q
          est.append(e)
        cache={}
        def S(c,a_,b_):
          key=(c,a_,b_)
          if key not in cache:cache[key]=score(em[f0+cuts[c]:f0+cuts[c+1]],TW[G[0]+a_:G[0]+b_+1])
          return cache[key]
        # DP: durum = parcanin son kelimesi
        D={};B={}
        for b_ in range(0,min(m-1,est[0]+6)+1):
          if C==1 and b_!=m-1:continue
          D[(0,b_)]=S(0,0,b_);B[(0,b_)]=None
        for c in range(1,C):
          for (cc,bp),v in list(D.items()):
            if cc!=c-1 or v<-1e8:continue
            for a_ in range(max(0,bp-5),min(m-1,bp+1)+1):
              lo=max(a_,bp,est[c]-6);hi=m-1 if c==C-1 else min(m-1,est[c]+6)
              for b_ in range(lo,hi+1):
                if c==C-1 and b_!=m-1:continue
                val=v+S(c,a_,b_)-LAM*max(0,bp-a_+1)
                if val>D.get((c,b_),-1e18):D[(c,b_)]=val;B[(c,b_)]=(bp,a_)
        if (C-1,m-1) in D and D[(C-1,m-1)]>-1e8:
          path=[];b_=m-1
          for c in range(C-1,-1,-1):
            bk=B[(c,b_)];a_=bk[1] if bk else 0;path.append((c,a_,b_));b_=bk[0] if bk else None
          path.reverse();segs=[]
          for c,a_,b_ in path:
            ws=words_in(em[f0+cuts[c]:f0+cuts[c+1]],TW[G[0]+a_:G[0]+b_+1],TX[G[0]+a_:G[0]+b_+1],stride,cuts[c]*stride)
            for q,(st,en) in enumerate(ws):segs.append((a_+q,st,en))
          rep=sum(max(0,path[c-1][2]-path[c][1]+1) for c in range(1,len(path)))
          if rep:NREP.append(('%d:%d'%(s,a+1),rep,[(p[1],p[2]) for p in path],[round(z*fs,1) for z in cuts[1:-1]]))
          if not rep:segs=None
    if segs is None:segs=[(q,round((wt[g]['start']-offs[a])*1000),round((wt[g]['end']-offs[a])*1000)) for q,g in enumerate(G)]
    L=round((offs[a+1]-offs[a])*1000);o=[]
    # kelime basini sesin gercekten basladigi ana kaydir (sessizlik kelimeye dahil edilmesin)
    if TRIM is not None and f1-f0>5:
      ra=rms[f0:f1];thr=float(torch.quantile(ra,0.95))-TRIM;sm=ra.tolist();ns=[]
      for q,st,en in segs:
        fa=int(st/stride);fb=max(fa+1,int(en/stride)-2)
        while fa<fb and fa<len(sm) and sm[fa]<thr:fa+=1
        ns.append((q,max(st,min(int(fa*stride),en-20)),en))
      segs=ns
    for q,st,en in sorted(segs,key=lambda z:z[1]):
      st=max(0,min(st,L-1));en=min(L,max(st+1,en));o+=[q,q+1,st,en]
    out['%d:%d'%(s,a+1)]=o
  NSIL.clear()
  for f in os.listdir('w'):os.remove('w/'+f)
  json.dump(out,open(OUT,'w'),separators=(',',':'))
  print('sure',s,'ayet',n,'kelime',len(words),'sn',round(time.time()-t0),'uzun_kelime',LONG[0],'tekrarli_ayet',sum(1 for z in NREP if z[0].startswith('%d:'%s)),flush=True)
AOFF=0
# SUB="24:1-30,31-64": cok uzun sureyi ayet gruplari halinde isle (bellek siniri)
SUB=os.environ.get('SUB','')
if SUB:
  ss,rg=SUB.split(':');ss=int(ss);SUR=[];full=Q[ss-1];SAVED={}
  for part in rg.split(','):
    a0,a1=map(int,part.split('-'));AOFF=a0-1;Q[ss-1]=full[a0-1:a1]
    try:proc(ss)
    except Exception as ex:print("HATA",ss,part,repr(ex)[:200],flush=True)
    for k in [k for k in out if k.startswith('%d:'%ss)]:
      v=out.pop(k);a=int(k.split(':')[1]);SAVED['%d:%d'%(ss,a+AOFF)]=v
    json.dump(SAVED,open(OUT,'w'),separators=(',',':'))
  Q[ss-1]=full;AOFF=0;out.update(SAVED)
for s in SUR:
  try:proc(s)
  except Exception as ex:
    print("HATA",s,repr(ex)[:200],flush=True)
    if os.environ.get('TB'):import traceback;traceback.print_exc()
    for f in os.listdir("w"):os.remove("w/"+f)
print('TEKRAR ORNEKLERI');[print(z) for z in NREP[:60]]
