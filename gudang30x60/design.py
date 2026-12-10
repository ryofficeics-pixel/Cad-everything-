"""Parameter desain + analisis portal frame 2D (pendahuluan, kekakuan matriks). Semua ASUMSI tertera di sheet Excel."""
import math, numpy as np

# ---------- parameter ----------
P = dict(
    L=30.0, LEN=60.0, H=6.0, SLOPE=10.0, BAY=6.0, FFL=0.70, OVH=0.5,
    fy=240.0, E=200000.0,           # BJ37
    DL_roof=0.30, LL_roof=0.58,     # kN/m2 (bobot rangka+atap+MEP ; hidup atap tereduksi)
    q_wind=0.50, G=0.85, GCpi=0.18, # kN/m2
)
# IWF (JIS): nama, d, bf, tw, tf  [mm]
SECT = [("IWF 300x150x6.5x9",300,150,6.5,9),("IWF 350x175x7x11",350,175,7,11),("IWF 400x200x8x13",400,200,8,13),
        ("IWF 450x200x9x14",450,200,9,14),("IWF 500x200x10x16",500,200,10,16),("IWF 600x200x11x17",600,200,11,17),
        ("IWF 700x300x13x24",700,300,13,24),("IWF 800x300x14x26",800,300,14,26),("IWF 900x300x16x28",900,300,16,28)]

def props(s):
    n,d,b,tw,tf=s; hw=d-2*tf
    A=(2*b*tf+hw*tw)*1.027
    Ix=(2*(b*tf**3/12+b*tf*((d-tf)/2)**2)+tw*hw**3/12)*1.03
    Iy=(2*tf*b**3/12+hw*tw**3/12)*1.03
    Zx=(b*tf*(d-tf)+tw*hw**2/4)*1.02; Sx=Ix/(d/2)
    J=(2*b*tf**3+hw*tw**3)/3
    Cw=Iy*(d-tf)**2/4
    return dict(name=n,d=d,bf=b,tw=tw,tf=tf,A=A,Ix=Ix,Iy=Iy,Zx=Zx,Sx=Sx,J=J,Cw=Cw,
                rx=math.sqrt(Ix/A),ry=math.sqrt(Iy/A),kgm=A*7.85e-3)

# ---------- solver ----------
def solve(sc, sr, loads, nel=8):
    """sc kolom, sr rafter (props). loads(gen) -> dict. Return envelope per case."""
    a=math.radians(P['SLOPE']); L=P['L']; h=P['H']; rise=L/2*math.tan(a)
    nodes=[(0,0),(0,h),(L/2,h+rise),(L,h),(L,0)]
    mem=[(0,1,sc),(1,2,sr),(2,3,sr),(3,4,sc)]
    # subdivide
    X=[];els=[];mid=[]
    nid={}
    def addn(p):
        X.append(p);return len(X)-1
    ids=[addn(p) for p in nodes]
    for mi,(i,j,s) in enumerate(mem):
        pi=np.array(nodes[i],float);pj=np.array(nodes[j],float)
        prev=ids[i]
        for k in range(1,nel+1):
            nxt=ids[j] if k==nel else addn(tuple(pi+(pj-pi)*k/nel))
            els.append((prev,nxt,s,mi));prev=nxt
    n=len(X);K=np.zeros((3*n,3*n))
    def tmat(i,j):
        d=np.array(X[j])-np.array(X[i]);l=np.hypot(*d);c,s_=d/l
        T=np.zeros((6,6));R=np.array([[c,s_,0],[-s_,c,0],[0,0,1]]);T[:3,:3]=R;T[3:,3:]=R
        return l,c,s_,T
    kloc={}
    for e,(i,j,s,mi) in enumerate(els):
        l,c,s_,T=tmat(i,j);E=P['E'];A=s['A']*1e-6;I=s['Ix']*1e-12  # m2,m4 ; E kN/m2
        E=P['E']*1e3
        k=np.array([[A*E/l,0,0,-A*E/l,0,0],[0,12*E*I/l**3,6*E*I/l**2,0,-12*E*I/l**3,6*E*I/l**2],
                    [0,6*E*I/l**2,4*E*I/l,0,-6*E*I/l**2,2*E*I/l],[-A*E/l,0,0,A*E/l,0,0],
                    [0,-12*E*I/l**3,-6*E*I/l**2,0,12*E*I/l**3,-6*E*I/l**2],[0,6*E*I/l**2,2*E*I/l,0,-6*E*I/l**2,4*E*I/l]])
        kloc[e]=(k,T,l)
        dof=[3*i,3*i+1,3*i+2,3*j,3*j+1,3*j+2]
        kg=T.T@k@T
        for a_,da in enumerate(dof):
            for b_,db in enumerate(dof):K[da,db]+=kg[a_,b_]
    fixed=[0,1,3*4*0+0]  # placeholder
    base=[ids[0],ids[4]]
    fix=[3*base[0],3*base[0]+1,3*base[1],3*base[1]+1]  # sendi
    free=[d for d in range(3*n) if d not in fix]
    res={}
    for name,gen in loads.items():
        F=np.zeros(3*n);fe={}
        for e,(i,j,s,mi) in enumerate(els):
            k,T,l=kloc[e];qx,qy=gen(mi,X[i],X[j])   # kN/m lokal
            f=np.array([qx*l/2,qy*l/2,qy*l**2/12,qx*l/2,qy*l/2,-qy*l**2/12])  # beban nodal ekuivalen
            fe[e]=f
            fg=T.T@f
            dof=[3*i,3*i+1,3*i+2,3*j,3*j+1,3*j+2]
            for a_,da in enumerate(dof):F[da]+=fg[a_]
        u=np.zeros(3*n);u[free]=np.linalg.solve(K[np.ix_(free,free)],F[free])
        R=K@u-F  # reaksi tumpuan global
        out=[]
        for e,(i,j,s,mi) in enumerate(els):
            k,T,l=kloc[e];dof=[3*i,3*i+1,3*i+2,3*j,3*j+1,3*j+2]
            f=k@(T@u[dof])-fe[e]
            out.append((mi,f))   # N1,V1,M1,N2,V2,M2 (lokal)
        res[name]=dict(u=u,X=X,R=(R[3*base[0]],R[3*base[0]+1],R[3*base[1]],R[3*base[1]+1]),f=out,ids=ids)
    return res

def build_loads():
    a=math.radians(P['SLOPE']);B=P['BAY']
    def loc(fx,fy,i,j):  # gaya global per m -> lokal
        d=np.array(j)-np.array(i);l=np.hypot(*d);c,s=d/l
        return fx*c+fy*s, -fx*s+fy*c
    def grav(w):  # kN/m2 horizontal projection
        def g(mi,i,j):
            if mi in (0,3):return 0.0,0.0
            d=np.array(j)-np.array(i);dxl=abs(d[0])/np.hypot(*d)
            return loc(0,-w*B*dxl,i,j)
        return g
    def wind(pw,pl,prw,prl):   # p toward surface; windward = kiri
        def g(mi,i,j):
            if mi==0:return loc(pw*B,0,i,j)       # dinding kiri: gaya +x
            if mi==3:return loc(-pl*B*-1,0,i,j) if False else loc(-pl*B,0,i,j)  # kanan: toward surface = -x ; suction pl<0 -> +x
            if mi==1:n=np.array([-math.sin(a),math.cos(a)]);f=-prw*B*n;return loc(f[0],f[1],i,j)
            n=np.array([math.sin(a),math.cos(a)]);f=-prl*B*n;return loc(f[0],f[1],i,j)
        return g
    q=P['q_wind'];G=P['G'];ci=P['GCpi']
    cases={}
    cases['D']=grav(P['DL_roof']);cases['L']=grav(P['LL_roof'])
    for tag,sgn in (('Wa',+1),('Wb',-1)):
        cases[tag]=wind(q*(G*0.8-sgn*ci),q*(G*-0.5-sgn*ci),q*(G*-0.9-sgn*ci),q*(G*-0.5-sgn*ci))
    return cases

def combos():
    return {'1.4D':{'D':1.4},'1.2D+1.6L':{'D':1.2,'L':1.6},
            '1.2D+1.0Wa+0.5L':{'D':1.2,'Wa':1,'L':.5},'1.2D+1.0Wb+0.5L':{'D':1.2,'Wb':1,'L':.5},
            '0.9D+1.0Wa':{'D':.9,'Wa':1},'0.9D+1.0Wb':{'D':.9,'Wb':1}}

def envelope(sc,sr):
    res=solve(sc,sr,build_loads())
    env={0:[0,0,0],1:[0,0,0],2:[0,0,0],3:[0,0,0]}  # per member: max|M|, max|N| (kompresi), max|V|
    gov={}
    for cn,cf in combos().items():
        for mi in range(4):
            M=0;N=0;V=0
            for k in range(len(res['D']['f'])):
                m,_=res['D']['f'][k]
                if m!=mi:continue
                f=sum(c*res[nm]['f'][k][1] for nm,c in cf.items())
                M=max(M,abs(f[2]),abs(f[5]));N=max(N,abs(f[0]),abs(f[3]));V=max(V,abs(f[1]),abs(f[4]))
            if M>env[mi][0]:env[mi][0]=M;gov[(mi,'M')]=cn
            env[mi][1]=max(env[mi][1],N);env[mi][2]=max(env[mi][2],V)
    # reaksi tumpuan per kombinasi
    reac={}
    for cn,cf in combos().items():
        reac[cn]=[sum(c*res[nm]['R'][t] for nm,c in cf.items()) for t in range(4)]
    return res,env,reac,gov

# ---------- cek kapasitas (SNI 1729:2020 / AISC 360 ringkas) ----------
def cap(s,Lb,KLx,KLy,fy=None):
    fy=fy or P['fy'];E=P['E']
    A=s['A'];rx=s['rx'];ry=s['ry']
    sl=max(KLx*1e3/rx,KLy*1e3/ry);Fe=math.pi**2*E/sl**2
    Fcr=0.658**(fy/Fe)*fy if fy/Fe<=2.25 else 0.877*Fe
    Pn=Fcr*A/1e3  # kN
    Mp=fy*s['Zx']/1e6 # kNm
    # LTB (F2), Cb=1.0 konservatif->1.14 diabaikan
    ho=s['d']-s['tf'];rts=math.sqrt(math.sqrt(s['Iy']*s['Cw'])/s['Sx'])
    Lp=1.76*ry*math.sqrt(E/fy)/1e3;c=1;
    Lr=1.95*rts*E/(0.7*fy)*math.sqrt(s['J']*c/(s['Sx']*ho)+math.sqrt((s['J']*c/(s['Sx']*ho))**2+6.76*(0.7*fy/E)**2))/1e3
    if Lb<=Lp:Mn=Mp
    elif Lb<=Lr:Mn=min(Mp,1.0*(Mp-(Mp-0.7*fy*s['Sx']/1e6)*(Lb-Lp)/(Lr-Lp)))
    else:
        Fcr_b=1.0*math.pi**2*E/(Lb*1e3/rts)**2*math.sqrt(1+0.078*s['J']*c/(s['Sx']*ho)*(Lb*1e3/rts)**2);Mn=min(Mp,Fcr_b*s['Sx']/1e6)
    # kompak flens/web (fy240, semua kandidat dicek)
    lam_f=s['bf']/2/s['tf'];lam_w=(s['d']-2*s['tf'])/s['tw']
    ok_c=lam_f<=0.38*math.sqrt(E/fy) and lam_w<=3.76*math.sqrt(E/fy)
    return dict(phiPn=0.9*Pn,phiMn=0.9*Mn,Mp=Mp,compact=ok_c,Lp=Lp,Lr=Lr,sl=sl)

def check(s,Mu,Nu,KLx,KLy,Lb):
    c=cap(s,Lb,KLx,KLy);r=Nu/c['phiPn']
    ratio=r+8/9*Mu/c['phiMn'] if r>=0.2 else Nu/(2*c['phiPn'])+Mu/c['phiMn']
    return ratio,c

def design(verbose=False):
    S=[props(s) for s in SECT]
    best=None
    for sc in S:
        for sr in S:
            res,env,reac,gov=envelope(sc,sr)
            # lendutan servis: D+L puncak, goyang W/ (0.6W) tinggi eave
            L=P['L']
            uy=-min(res['D']['u'][3*2+1]+res['L']['u'][3*2+1],0)*1000   # mm turun puncak
            ux=max(abs(res['Wa']['u'][3*1]),abs(res['Wb']['u'][3*1]))*1000*0.6
            if uy>L*1000/250 or ux>P['H']*1000/150:continue
            rc,cc=check(sc,env[0][0],env[0][1],2.2*P['H'],1.5,1.5)    # kolom: K=2.2 sway, Lb girt 1.5
            rr,cr=check(sr,env[1][0],env[1][1],P['L']/2/math.cos(math.radians(P['SLOPE'])),2.4,2.4)
            if rc>1 or rr>1 or not(cc['compact'] and cr['compact']):continue
            wt=sc['kgm']*2*P['H']+sr['kgm']*2*(P['L']/2/math.cos(math.radians(P['SLOPE'])))
            if best is None or wt<best[0]:best=(wt,sc,sr,res,env,reac,gov,uy,ux,rc,rr,cc,cr)
    return best

if __name__=='__main__':
    b=design()
    wt,sc,sr,res,env,reac,gov,uy,ux,rc,rr,cc,cr=b
    print(sc['name'],sr['name'],round(wt),'kg/frame',{k:[round(float(x)) for x in v] for k,v in env.items()},round(uy),round(ux),round(rc,2),round(rr,2))
    for k,v in reac.items():print(k,[round(x,1) for x in v])
