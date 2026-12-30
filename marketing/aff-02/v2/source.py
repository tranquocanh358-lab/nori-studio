import cv2 as c,numpy as np
c.setNumThreads(1)
v=c.VideoCapture('../video-3d/de-giaothua.mp4',c.CAP_FFMPEG,[c.CAP_PROP_N_THREADS,2]);v.set(1,2280)
A=[]
for i in range(144):
 ok,a=v.read();assert ok
 c.imwrite('/tmp/a2/%03d.png'%i,a,[c.IMWRITE_PNG_COMPRESSION,0])
 if i%12==0:A.append(c.resize(a,(153,272)))
c.imwrite('/tmp/grid.jpg',np.vstack([np.hstack(A[:6]),np.hstack(A[6:])]))
