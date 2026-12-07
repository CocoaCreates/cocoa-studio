"""Starting-lineup cycle: N Higgsfield lineup frames (same layout) -> one smooth looping video.
Every player gets the identical motion: photo wipe, number/name/details slide in with the same easing
and stagger, a glare that rides on the number's own pixels, then the same exit.
Usage: python3 build_lineup.py out.mp4 frame1.png frame2.png ... [--seconds-per 4] [--size 1920x1080]"""
import sys, subprocess, cv2, numpy as np

def args():
    a=sys.argv[1:]; out=a[0]; per=4.0; W,H=1920,1080; files=[]
    i=1
    while i<len(a):
        if a[i]=='--seconds-per': per=float(a[i+1]); i+=2
        elif a[i]=='--size': W,H=map(int,a[i+1].split('x')); i+=2
        else: files.append(a[i]); i+=1
    return out,files,per,W,H

def align(ref,img):
    s=cv2.SIFT_create(5000); g1=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY); g2=cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY)
    k1,d1=s.detectAndCompute(g1,None); k2,d2=s.detectAndCompute(g2,None)
    good=[m for m,n in cv2.BFMatcher().knnMatch(d1,d2,k=2) if m.distance<0.7*n.distance]
    p1=np.float32([k1[m.queryIdx].pt for m in good]); p2=np.float32([k2[m.trainIdx].pt for m in good])
    M,_=cv2.estimateAffinePartial2D(p1,p2,method=cv2.RANSAC,ransacReprojThreshold=1.5)
    return cv2.warpAffine(img,M,(ref.shape[1],ref.shape[0]),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE),M

def ease_out(t): t=np.clip(t,0,1); return 1-(1-t)**3
def ease_in(t): t=np.clip(t,0,1); return t**3
def ease_io(t): t=np.clip(t,0,1); return t*t*(3-2*t)

def shift(img,dx,dy=0):
    M=np.float32([[1,0,dx],[0,1,dy]]); o=cv2.warpAffine(img,M,(img.shape[1],img.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    return o[...,None] if o.ndim==2 else o

def main():
    out,files,per,W,H=args()
    fr=[cv2.resize(cv2.imread(f),(W,H),interpolation=cv2.INTER_AREA) for f in files]
    ref=fr[0]; al=[ref]+[align(ref,f)[0] for f in fr[1:]]
    st=np.stack([cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32) for f in al])
    sd=st.std(0)
    chg=(sd>14).astype(np.uint8)
    chg=cv2.morphologyEx(chg,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    split=int(W*0.487)  # layout: photo panel left, text block right (fixed lineup template)
    # photo mask: convex hull of changing pixels left of split, eroded a bit
    pm=chg.copy(); pm[:,split:]=0; pm[:int(H*0.14)]=0
    cnts,_=cv2.findContours(pm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    hull=cv2.convexHull(np.vstack(cnts))
    photo=np.zeros((H,W),np.float32); cv2.fillConvexPoly(photo,hull,1.0)
    photo=cv2.erode(photo,np.ones((max(3,W//110),)*2,np.uint8)); photo=cv2.GaussianBlur(photo,(0,0),1.2)[...,None]
    # clean text-area background: inpaint every player's text out of frame 1
    stack=np.stack(al).astype(np.float32); med=np.median(stack,0)
    tx=np.zeros((H,W),np.uint8)
    for f in al:
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); tx|=(g>85).astype(np.uint8)
    tx[:,:split]=0; tx[:int(H*0.235)]=0
    tx=cv2.dilate(tx,np.ones((9,9),np.uint8))
    # whole text block (numbers, names, details incl. their drop shadows) is rebuilt from the plain navy field
    ys_,xs_=np.where(tx>0); tx[ys_.min():ys_.max()+1, max(split,xs_.min()-W//60):]=1
    keep=(1-tx).astype(np.float32)[...,None]; src=al[0].astype(np.float32)
    navy=(keep[...,0]*(cv2.cvtColor(al[0],cv2.COLOR_BGR2GRAY)<70)*(np.arange(H)[:,None]>H*0.24)).astype(np.float32)[...,None]
    fillv=np.zeros_like(src); got=np.zeros(src.shape[:2]+(1,),np.float32)
    for sig in (W/80,W/30,W/10,W/4):
        num=cv2.GaussianBlur(src*navy,(0,0),sig); den=cv2.GaussianBlur(navy,(0,0),sig)
        den=den[...,None] if den.ndim==2 else den
        ok=((den>0.05)&(got<0.5)).astype(np.float32)
        fillv=fillv+ok*num/np.maximum(den,1e-6); got=np.maximum(got,ok)
    fillv=cv2.GaussianBlur(fillv,(0,0),W/200)
    soft=cv2.GaussianBlur(cv2.erode(keep[...,0],np.ones((W//40,W//40),np.uint8)),(0,0),W/90)[...,None]
    bg=src*soft+fillv*(1-soft)
    tm=chg.copy(); tm[:,:split]=0; tm[:int(H*0.235)]=0
    rows=np.where(tm.sum(1)>2)[0]
    # row bands: number / name / detail lines, separated by empty rows
    bands=[]; s=rows[0]; p=rows[0]
    for r in rows[1:]:
        if r-p>H*0.012: bands.append((s,p)); s=r
        p=r
    bands.append((s,p))
    bands=[(max(0,a-6),min(H,b+6)) for a,b in bands]
    print('split',split,'bands',bands)
    alphas=[]
    for f in al:
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)
        a=np.clip((g-48)/50,0,1); a[:,:split]=0; a[:int(H*0.235)]=0   # letters only (gold/white), never the navy field
        alphas.append(a[...,None])
    base=al[0].astype(np.float32)*(1-photo)  # static frame minus photo
    # text region of base replaced with clean bg
    tmask=np.zeros((H,W,1),np.float32); tmask[:,split:]=1
    base=base*(1-tmask)+bg*tmask*(1-photo)
    n=len(al); fps=24; P=int(round(per*fps)); total=n*P
    TR=20   # transition length (frames)
    def band_mask(b):
        m=np.zeros((H,W,1),np.float32); m[b[0]:b[1]]=1; return m
    bm=[band_mask(b) for b in bands]
    num_b=0  # first band = jersey number (after the fixed 'AGGIES STARTING LINEUP' which is static)
    # identify number band as tallest band
    num_b=int(np.argmax([b[1]-b[0] for b in bands]))
    # photo polygon tilt for wipe direction
    ys,xs2=np.where(photo[...,0]>0.5); px0,px1=xs2.min(),xs2.max()
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    slant=0.18
    def player_layers(i,local,phase):
        # returns (text_rgb_premult, text_alpha) for player i given animation progress
        img=al[i].astype(np.float32); A=alphas[i]
        rgb=np.zeros((H,W,3),np.float32); acc=np.zeros((H,W,1),np.float32)
        for k,(b,m) in enumerate(zip(bands,bm)):
            delay=3*k
            if phase=='in':
                t=ease_out((local-delay)/14); dx=(1-t)*70; op=t
            else:
                t=ease_in((local-k)/8); dx=-t*50; op=1-t
            if op<=0: continue
            lay=shift(img*A*m,dx); la=shift(A*m,dx)
            rgb+=lay*op; acc+=la*op
        return rgb,np.clip(acc,0,1)
    def glare(i,local):
        # local: frame within hold; glare band moves across the number using the number's own alpha
        t=ease_io((local-0)/30)
        if t<=0 or t>=1: return None
        b=bands[num_b]; A=alphas[i]*bm[num_b]
        xs3=np.where(A[...,0].sum(0)>0)[0]; x0,x1=xs3.min()-40,xs3.max()+40
        cx=x0+(x1-x0)*t
        band=np.exp(-((xx-cx+(yy-(b[0]+b[1])/2)*slant)/(W/53.0))**2)[...,None]
        return band*A
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-',
        '-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for f in range(total):
        seg=f//P; local=f%P
        cur=seg; nxt=(seg+1)%n
        tstart=P-TR  # transition into next player starts here
        frame=base.copy()
        # photo
        if local<tstart:
            ph=al[cur].astype(np.float32)
        else:
            q=ease_io((local-tstart)/TR)
            edge=px0+(px1-px0+200)*q-100
            wm=np.clip((edge-(xx+(yy-H/2)*slant))/40+0.5,0,1)[...,None]
            ph=al[cur].astype(np.float32)*(1-wm)+al[nxt].astype(np.float32)*wm
            # gold light on the wipe edge
            glow=np.exp(-((xx+(yy-H/2)*slant-edge)/10)**2)[...,None]*np.sin(np.pi*q)
            ph=ph+glow*np.array([40,170,240],np.float32)*0.9
        frame=frame+ph*photo
        # text
        rgb=np.zeros((H,W,3),np.float32); a=np.zeros((H,W,1),np.float32)
        if local<tstart:
            # entering phase for first TR frames of the segment is handled by previous segment's tail; here: hold
            r,al_=player_layers(cur,999,'in')
            # if we are within the first frames after a transition, continue the enter animation
            enter_local=local+TR-10
            if enter_local<40: r,al_=player_layers(cur,enter_local,'in')
            rgb,a=r,al_
            g=glare(cur,local-24)
            if g is not None:
                gold=np.array([170,235,255],np.float32)
                rgb=rgb+g*(gold*1.3-rgb/np.maximum(a,1e-3)*0.0)*1.0; a=np.clip(a,0,1)
        else:
            lt=local-tstart
            r1,a1=player_layers(cur,lt,'out')
            r2,a2=player_layers(nxt,lt-10,'in')
            rgb=r1+r2; a=np.clip(a1+a2,0,1)
        frame=frame*(1-a)+rgb
        p.stdin.write(np.clip(frame,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
main()
