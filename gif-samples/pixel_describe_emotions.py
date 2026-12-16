"""Individually authored emotional and evaluative scenes; visual review deferred."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_disappointed(f,n):
    c=Canvas();t=f/n
    # A disappointed child looks at an empty gift box after opening it.
    draw_portrait(c,29,5,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    line(c,[(13,23),(22,20)],'K',2);line(c,[(35,20),(44,23)],'K',2)
    c.rect(17,29,6,3,'K');c.rect(36,29,6,3,'K');line(c,[(21,41),(28,37),(36,41)],'K',3)
    poly(c,[(39,49),(67,49),(73,58),(73,72),(39,72)],'O');c.rect(42,53,27,6,'o')
    d=round(4*sin(t*2*pi));poly(c,[(40,48),(34,33+d),(59,29+d),(67,45)],'Y');line(c,[(40,47),(66,44)],'y',2)
    c.outline();return c


def frame_disappointing(f,n):
    c=Canvas();t=f/n
    # A beautiful-looking ice cream falls from its cone before it can be eaten.
    poly(c,[(23,33),(54,33),(39,73)],'T')
    for i in range(3):line(c,[(28+i*5,42),(40+i*3,50)],'t',2)
    x=39+round(21*min(1,t*3));y=19+round(40*max(0,t-.3)/.7)
    poly(c,[(x-13,y),(x-10,y-9),(x,y-13),(x+10,y-9),(x+13,y),(x+9,y+8),(x-9,y+8)],'M')
    c.rect(x-5,y-7,5,4,'L')
    if t>.7:poly(c,[(45,73),(55,68),(70,68),(76,74),(57,76)],'m')
    c.outline();return c


def frame_frightened(f,n):
    c=Canvas();t=f/n
    draw_portrait(c,29,12,shirt='P',shirt_sh='p',hair='A',expr='neutral')
    for x in (11,34):
        c.rect(x,30,11,10,'W');c.rect(x+5,33,4,5,'K')
    line(c,[(12,24),(20,21)],'H',3);line(c,[(34,21),(43,24)],'H',3)
    poly(c,[(22,43),(30,40),(38,43),(38,53),(22,53)],'K');c.rect(24,43,12,4,'W')
    # A large spider drops on a thread beside the startled face.
    y=16+round(9*sin(t*2*pi));line(c,[(65,3),(65,y)],'D',1)
    c.rect(60,y,11,13,'K');c.rect(62,y+10,7,6,'D')
    for k in range(4):
        line(c,[(60,y+2+k*3),(55,y+k*3),(51,y+5+k*3)],'K',2)
        line(c,[(70,y+2+k*3),(74,y+k*3),(77,y+5+k*3)],'K',2)
    c.outline();return c


def frame_embarrassing(f,n):
    c=Canvas();t=f/n
    # A speaker at a lectern discovers an accidental stain on their shirt.
    draw_portrait(c,40,5,shirt='W',shirt_sh='N',hair='h',expr='neutral')
    c.rect(18,30,9,7,'M');c.rect(53,30,9,7,'M');line(c,[(30,41),(40,38),(50,41)],'K',2)
    poly(c,[(36,50),(44,48),(50,55),(45,60),(34,59),(31,54)],'T')
    d=round(2*sin(t*2*pi));line(c,[(61,50),(66,42+d),(66,30+d)],'S',6)
    c.rect(12,65,56,7,'t');c.rect(19,72,42,5,'T')
    c.outline();return c


def frame_awful(f,n):
    c=Canvas();t=f/n
    # Spoiled food with mould and unpleasant vapour.
    poly(c,[(10,49),(19,36),(38,34),(55,40),(70,51),(67,65),(16,69)],'T')
    poly(c,[(16,50),(29,44),(42,49),(56,43),(65,53),(60,61),(22,62)],'g')
    for x,y in ((23,48),(40,54),(53,47)):c.rect(x,y,8,7,'P')
    for i in range(3):
        x=24+i*16;d=round(3*sin(t*2*pi+i));line(c,[(x,31),(x-3+d,24),(x+3+d,18),(x,10)],'G',4)
    c.outline();return c


def frame_attractive(f,n):
    c=Canvas();t=f/n
    # A carefully arranged bouquet draws attention through colour and symmetry.
    for x,y,col in ((22,22,'M'),(40,13,'R'),(58,22,'Y')):
        line(c,[(40,59),(x,y+8)],'g',4)
        for i in range(5):
            a=i*2*pi/5;xx=x+round(7*cos(a));yy=y+round(7*sin(a));c.rect(xx-4,yy-4,9,9,col)
        c.rect(x-3,y-3,7,7,'O')
    poly(c,[(19,43),(61,43),(49,72),(31,72)],'C');poly(c,[(39,45),(49,72),(39,72)],'c')
    d=round(2*sin(t*2*pi));line(c,[(12,8-d),(12,19+d)],'Y',2);line(c,[(6-d,14),(18+d,14)],'Y',2)
    c.outline();return c


def frame_cruel(f,n):
    c=Canvas();t=f/n
    # One child mocks another child's distress rather than helping.
    draw_portrait(c,22,18,shirt='R',shirt_sh='r',hair='h',expr='neutral')
    draw_portrait(c,58,18,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    line(c,[(9,35),(17,38)],'K',2);line(c,[(28,38),(35,35)],'K',2)
    c.rect(14,47,15,7,'K');c.rect(16,47,11,3,'W')
    line(c,[(48,35),(53,32)],'K',2);line(c,[(64,32),(69,35)],'K',2);line(c,[(51,50),(58,46),(65,50)],'K',2)
    d=round(7*t);c.rect(48,39+d,3,5,'C');c.rect(68,39+d,3,5,'C')
    poly(c,[(31,7),(47,7),(47,21),(38,21),(34,26),(34,21),(31,21)],'W');line(c,[(36,11),(42,17),(36,17),(42,11)],'R',2)
    c.outline();return c

EMOTIONS={
 'disappointed':(frame_disappointed,'A child opens an empty gift box and looks let down.'),
 'disappointing':(frame_disappointing,'A promising ice cream falls from its cone before it can be eaten.'),
 'frightened':(frame_frightened,'A startled face reacts to a spider descending beside it.'),
 'embarrassing':(frame_embarrassing,'A public speaker discovers an unfortunate visible stain on their shirt.'),
 'awful':(frame_awful,'Spoiled mouldy food emits unpleasant vapour.'),
 'attractive':(frame_attractive,'A balanced, colourful bouquet draws the eye.'),
 'cruel':(frame_cruel,'One child mocks another child who is visibly upset.'),
}
