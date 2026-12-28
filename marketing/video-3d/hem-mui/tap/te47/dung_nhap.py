# Dựng nháp một cảnh: python dung_nhap.py c_00 THUMUC [--buoc 1] [--mau 6] [--rong 270]
import argparse, importlib, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chung47
import bpy

ap = argparse.ArgumentParser()
ap.add_argument('canh')
ap.add_argument('ra')
ap.add_argument('--buoc', type=int, default=1)
ap.add_argument('--mau', type=int, default=6)
ap.add_argument('--rong', type=int, default=270)
ap.add_argument('--khung', help='chỉ dựng các khung này, ví dụ 0,15,30')
a = ap.parse_args()
c = importlib.import_module(a.canh)
t0 = time.time()
C = c.dung()
S = bpy.context.scene
R = S.render
R.engine, R.resolution_x, R.resolution_y, R.fps = 'CYCLES', a.rong, a.rong * 16 // 9, 30
R.use_persistent_data = True
y = S.cycles
y.device, y.samples, y.use_denoising, y.use_adaptive_sampling = 'CPU', a.mau, True, True
y.max_bounces, y.diffuse_bounces, y.sample_clamp_indirect = 4, 2, 6
print('DUNG %.0fs' % (time.time() - t0))
n0, n1 = round(c.KHUNG[0] * 30), round(c.KHUNG[1] * 30)
ds = [n0 + int(x) for x in a.khung.split(',')] if a.khung else range(n0, n1, a.buoc)
os.makedirs(a.ra, exist_ok=True)
for n in ds:
    t1 = time.time()
    c.dat(n / 30)
    R.filepath = os.path.join(a.ra, '%04d.png' % n)
    bpy.ops.render.render(write_still=True)
    print('KHUNG %d %.1fs' % (n, time.time() - t1), flush=True)
