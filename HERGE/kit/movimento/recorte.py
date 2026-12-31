"""Tira o fundo verde das folhas do GPT e separa as pecas. recorta(png)->RGBA; pecas(rgba)->[(x,y,w,h,imagem)] em ordem de leitura."""
import numpy as np, cv2
def recorta(p):
    b=cv2.imread(p).astype(np.float32); B,G,R=b[...,0],b[...,1],b[...,2]
    m=np.maximum(R,B); v=G-m                                   # quanto o verde sobra
    fundo=np.median(np.concatenate([v[:8].ravel(),v[-8:].ravel()]))
    a=1-np.clip((v-18)/(fundo*.80-18),0,1)
    a[a<.04]=0; a[a>.96]=1
    g=np.where(v>0,m,G)                                        # tira o verde que vaza na borda
    # cor da borda: desfaz a mistura com o verde
    fb=np.median(b[:8].reshape(-1,3),0); A=np.maximum(a,.15)[...,None]
    c=np.dstack([B,G,R]); dm=(c-(1-a[...,None])*fb)/A; borda=((a>0)&(a<1))[...,None]
    c=np.where(borda,np.clip(dm,0,255),c); c[...,1]=np.where(v>0,np.minimum(c[...,1],np.maximum(c[...,0],c[...,2])),c[...,1])
    # encolhe 1 px de borda suja
    a2=cv2.erode(a,np.ones((2,2),np.uint8)); a2=cv2.GaussianBlur(a2,(0,0),.6)
    return np.dstack([np.clip(c,0,255),a2*255]).astype(np.uint8)
def pecas(im,junta=9,minimo=250):
    m=(im[...,3]>60).astype(np.uint8); d=cv2.dilate(m,np.ones((junta,junta),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(d)
    o=[]
    for i in range(1,n):
        x,y,w,h,_=s[i]
        if (m*(l==i)).sum()<minimo: continue
        q=im[y:y+h,x:x+w].copy(); q[l[y:y+h,x:x+w]!=i]=0; o.append((int(x),int(y),int(w),int(h),q))
    return o
if __name__=='__main__':
    import sys
    for p in sys.argv[1:]:
        im=recorta(p); print(p); [print('  ',q[:4]) for q in pecas(im)]
