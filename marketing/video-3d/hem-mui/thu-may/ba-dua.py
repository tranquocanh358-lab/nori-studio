"""Đo máy trên cảnh ba nhân vật của nhan-vat/chung_canh.py (Trâu, bà Rùa, Vịt, sân đêm, đèn mặt, máy đứng yên). Vịt thở, gõ chân, chớp mắt."""
import os,sys
KHUNG=(0,2)
def dung():
    global G
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../nhan-vat/chung_canh.py');cu=sys.argv;sys.argv=[p];G={'__file__':os.path.abspath(p)};exec(open(p).read().split('R=S.render;')[0].replace("nguoi('vit'","VN=nguoi('vit'"),G);sys.argv=cu
def dat(t):
    v=G['VN'];v._neo.parent=None;v.dat(round(t*30),**G['vit'].dung_khong(t));G['S'].view_layers[0].update();v._neo.parent=G['bpy'].data.objects['cum_vit']
