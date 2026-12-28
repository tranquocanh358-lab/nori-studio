"""Đồ chung cho các cảnh của Vịt và Gà trong "Té lần thứ 47".

Mỗi cảnh c_*.py có: KHUNG=(t0,t1), dung() dựng một lần, dat(t) đặt nhân vật, máy, đèn theo giây thật của phim.
Nhân vật đứng trong một "cụm" (chỗ, hướng, cỡ); bên trong cụm vẫn dùng đúng dat() của nhân vật."""
import math, os, sys
D = os.path.dirname(os.path.abspath(__file__))
H = os.path.abspath(os.path.join(D, '../..'))
sys.path[:0] = [D, os.path.join(H, 'nhan-vat'), os.path.join(H, 'san'), os.path.join(H, 'do-vat/van')]
import bpy
from mathutils import Vector as V, Matrix as M, Euler
import san, tap2, do_san, duong
import vit, ga, dien

TI = dict(vit=.82, ga=.80)          # Vịt cao 0,85 m như chung_canh; Gà cao khoảng 1,55 m
FPS = 30


def T(*p):
    return M.Translation(p)


def Rz(do):
    return M.Rotation(math.radians(do), 4, 'Z')


def muot(a, b, t):
    k = min(1, max(0, (t - a) / (b - a)))
    return k * k * (3 - 2 * k)


def mix(a, b, k):
    return V(a).lerp(V(b), k)


class Dien:
    def __init__(s, ten, mod):
        truoc = set(bpy.data.objects)
        s.ten, s.nv = ten, mod.dung()
        s.nv.long(1)
        s.cum = bpy.data.objects.new('cum_' + ten, None)
        bpy.context.scene.collection.objects.link(s.cum)
        s.W = T(0, 0, 0)

    def dat(s, khung, d):
        """Đặt dáng trong hệ của nhân vật (chưa gắn vào cụm)."""
        van = getattr(s.nv, 'van', None)
        if s.nv._neo:
            s.nv._neo.parent = None
        if van:
            van.parent = None
        dien.ap(s.nv, khung, d)
        bpy.context.view_layer.update()

    def cho(s, W):
        """Đặt cả nhân vật (và ván của nó) vào chỗ: W gồm vị trí, hướng; cỡ lấy theo TI."""
        s.cum.matrix_basis = W
        s.nv._neo.parent = s.cum
        van = getattr(s.nv, 'van', None)
        if van:
            van.parent = s.cum

    def cho_dung(s, p, huong=0, nghieng=None):
        s.cho(T(*p) @ (nghieng or M.Identity(4)) @ Rz(huong) @ M.Scale(TI[s.ten], 4))

    def cham_dat(s, san_z=0.):
        """Hạ (nâng) cả nhân vật cho điểm thấp nhất vừa chạm sàn."""
        bpy.context.view_layer.update()
        van = getattr(s.nv, 'van', None)
        bo = {van, *van.children_recursive} if van else set()         # ván không tính
        day = min((o.matrix_world @ V(g)).z for o in s.cum.children_recursive if o.type == 'MESH' and not o.hide_render and o not in bo for g in o.bound_box)
        s.cum.matrix_basis = T(0, 0, san_z - day) @ s.cum.matrix_basis

    def vat(s):
        return [o for o in [*s.cum.children_recursive, *(getattr(s.nv, 'van', None) and [s.nv.van, *s.nv.van.children_recursive] or [])] if o.type != 'EMPTY']


class Canh:
    """Sân đêm, đèn mặt đi theo diễn viên, máy quay."""

    def __init__(s, dien_vien):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        san.dung('dem', tap=2)
        tap2.dung_cup()                 # ghi lại công suất lúc có điện để tắt, bật được
        s.S = bpy.context.scene
        s.dv = {t: Dien(t, dict(vit=vit, ga=ga)[t]) for t in dien_vien}
        s.cam = bpy.data.cameras.new('may')
        s.may = bpy.data.objects.new('may', s.cam)
        s.S.collection.objects.link(s.may)
        s.S.camera = s.may
        s.cam.clip_start = .03
        s.den, s.nhom = [], None
        s.co_dien = None
        s.S.view_settings.exposure = .55
        s.nguon(1)

    def giau(s, *nhom):
        """Giấu đồ che máy: 'bat' ván bật, 'ghe' ba ghế đỏ, 'quay' quầy trà."""
        ten = dict(bat=('mat-bat', 'hong-bat', 'mep-bat'), ghe=('ba-ghe',), quay=('quay-tra',))
        for o in bpy.data.objects:
            if any(o.name.startswith(ten[n]) or (n == 'bat' and o.get('bat')) for n in nhom):
                o.hide_render = o.hide_viewport = True

    def nguon(s, muc):
        if muc != s.co_dien:
            tap2.nguon(muc)
            s.co_dien = muc
            s._den(muc)

    def _den(s, muc):
        """Ba đèn chỉ rọi diễn viên, theo bảng den_mat của chung_canh.py (nhánh giat-b)."""
        for o in s.den:
            bpy.data.objects.remove(o)
        s.nhom = s.nhom or bpy.data.collections.new('nhan_den')
        for d in s.dv.values():
            for o in d.vat():
                if o.name not in s.nhom.objects:
                    s.nhom.objects.link(o)
        bo = ([((-1.9, -2.9, 1.8), 1.1, 85, (1, .86, .72)), ((2.2, -2.1, .5), 1.6, 28, (.75, .85, 1)), ((1.6, 1.8, 1.9), .7, 70, (1, .55, .8))] if muc else
              [((-.9, -3.1, .8), 2.6, 26, (.55, .66, 1)), ((-2.4, 1.7, 2.0), .6, 190, (.16, .22, 1)), ((2.5, 1.5, 1.5), .6, 190, (.24, .18, 1))])
        s.den, s.lech = [], []
        for i, (vi, co, w, mau) in enumerate(bo):
            l = bpy.data.lights.new('den_mat%d' % i, 'AREA')
            l.size, l.energy, l.color = co, w * (7 if muc else 1.8), mau
            o = bpy.data.objects.new(l.name, l)
            s.S.collection.objects.link(o)
            o.light_linking.receiver_collection = s.nhom
            s.den.append(o)
            s.lech.append(V(vi))

    def roi(s, tam, may=None):
        """Dời ba đèn theo diễn viên; may: hướng đèn quay theo phía máy đang đứng."""
        tam = V(tam)
        may = V(may if may is not None else s.may.location) - tam
        R = M.Rotation(math.atan2(may.x, -may.y), 3, 'Z')
        for o, v in zip(s.den, s.lech):
            o.location = tam + R @ v
            o.rotation_euler = (tam + V((0, 0, .2)) - o.location).to_track_quat('-Z', 'Y').to_euler()

    def quay(s, vi, nhin, mm, lac=0.):
        s.may.location = V(vi)
        s.may.rotation_euler = (V(nhin) - V(vi)).to_track_quat('-Z', 'Y').to_euler()
        s.may.rotation_euler.rotate_axis('Z', math.radians(lac))
        s.cam.lens = mm
        s.cam.sensor_fit, s.cam.sensor_height = 'VERTICAL', 36
