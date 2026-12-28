import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from atolye import *
h=lambda x,y: .12*np.sin(x*.5)*np.cos(y*.4)+1.2*sst(6,16,y)
GR=zemin('gr',h,dokulu('grm','#79c24a','#a8dc5a',.95,.8,.3,.05))
CM=cimen('cm',9000,(-4,4),(-3,6),h)
G=gok('g',[(0,'#ffe3b0'),(.25,'#8fd3ff'),(1,'#2f7fe0')])
B=bulut('b',1.6); B.location=(-3,14,7)
T=agac('ag',boy=1.4); T.location=(2.4,4,h(2.4,4))
gv=lambda P: smin(ell(P,(0,0,.62),(.46,.40,.60)),ell(P,(0,0,1.15),(.40,.36,.36)),.2)
a=Karakter('a',gv,(-.7,-.6,-.1),(.7,.6,1.7),.03,kil('am','#ff8a3c','#ff9d4e'),yuz=(0,1.18),aral=.155,gr=.115,agz=.25,iris='mavi',kapak='#f07a2c',kol=(.38,.80),bacak=(.17,.12),aym=plastik('ay','#3b5bdb'))
b_=Karakter('b',lambda P: kutu(P,(0,0,.6),(.42,.32,.58),.14),(-.6,-.5,-.1),(.6,.5,1.3),.03,kece('bm','#7a5cf0','#8f74ff'),yuz=(0,.82),aral=.15,gr=.085,kapak='#6a4ce0',kol=(.40,.60),bacak=(.18,.05))
tz=Toz(9,'#e8d9b8')
def pose(f):
    camera((.5,-7.2,1.7),(0,0,1.0),32,fst=3)
    isik((0,0,1),gunes=2.6,key=150,fill=60,rim=250,amb=.75)
    z=0; m=[dict(mo=0,mc=1),dict(mo=1.1,mc=1,dis=.8),dict(mo=1.1,mc=-1,kas=1,kasy=1,pup=.3),dict(lid=1,mc=1),dict(mo=0,mc=-1,kas=-1.2,lid=.3),dict(mo=.6,mc=.2,lid=.45)][f-1]
    a.pose((-.62,0,z),yaw=.12,L=(-.75,-.25,1.25+.05*f),R=(.6,-.35,.6),ez=.05*sn(f),bx=.05,**m); b_.pose((.65,0,0),yaw=-.2,L=(-.5,-.4,.45),R=(.75,-.1,1.2),**m); tz(f,1,(.65,-.4,0),1.,9)
if __name__ == '__main__': calistir(pose)
