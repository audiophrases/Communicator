"""Individual physical-action scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_bury(f,n):
    c=Canvas();t=f/n
    # A bulb is placed in a shallow hole, then covered with soil.
    c.rect(5,39,70,35,'T');poly(c,[(26,39),(31,62),(49,62),(54,39)],'H');c.rect(5,39,20,5,'G');c.rect(55,39,20,5,'G');d=round(27*min(1,t*1.7));poly(c,[(32,19+d),(48,19+d),(52,28+d),(45,38+d),(35,38+d),(28,28+d)],'Y');c.rect(38,13+d,4,8,'G')
    if t>.55:
        h=round(24*min(1,(t-.55)*3));c.rect(26,63-h,28,h,'T');c.rect(28,63-h,24,3,'H')
    c.outline();return c


def frame_destroy(f,n):
    c=Canvas();t=f/n
    # A small wooden structure collapses into disconnected fragments.
    d=round(17*max(0,t-.3)/.7);c.rect(5,72,70,4,'N')
    if t<.3:
        c.rect(23,30,34,41,'T');poly(c,[(17,30),(40,9),(63,30)],'R');c.rect(34,47,12,24,'H');c.rect(27,36,9,9,'C');c.rect(44,36,9,9,'C')
    else:
        poly(c,[(17-d//2,30+d),(40-d,9+d*2),(42-d,33+d*2)],'R');poly(c,[(42+d,10+d*2),(63+d//2,30+d),(48+d,33+d*2)],'r');poly(c,[(23-d//2,34+d),(36-d,37+d),(29-d,70),(11,70)],'T');poly(c,[(45+d,37+d),(57+d//2,33+d),(69,70),(48+d,70)],'T');c.rect(32,64,15,7,'H');c.rect(42,56+d//2,10,5,'T')
    c.outline();return c


def frame_escape(f,n):
    c=Canvas();t=f/n
    # A small bird flies out through the open door of a cage.
    c.rect(6,15,34,51,'N');c.rect(9,18,28,45,'W')
    for x in (11,18,25,32):c.rect(x,19,2,43,'D')
    c.rect(5,63,36,6,'H');line(c,[(40,31),(49,26),(49,51),(40,57)],'D',2);c.rect(37,34,5,21,'W')
    x=20+round(44*min(1,t*1.3));y=43-round(16*min(1,t*1.3));d=round(7*sin(t*8*pi));poly(c,[(x-9,y),(x-4,y-6),(x+6,y-6),(x+11,y),(x+5,y+6),(x-7,y+6)],'B');poly(c,[(x-2,y),(x-12,y-8+d),(x+4,y-4)],'C');poly(c,[(x+10,y-2),(x+16,y+1),(x+10,y+3)],'Y');c.rect(x+5,y-3,3,3,'K');c.outline();return c


def frame_stick(f,n):
    c=Canvas();t=f/n
    # A strip of adhesive tape fixes a note to a wall.
    c.rect(5,5,70,70,'N');c.rect(18,23,45,46,'W');c.rect(24,36,31,3,'B');c.rect(24,45,24,2,'N');c.rect(24,52,29,2,'N');d=round(17*(1-min(1,t*1.5)));poly(c,[(26,16-d),(53,12-d),(57,26-d),(29,30-d)],'Y');line(c,[(29,19-d),(53,16-d)],'L',3)
    if t>.65:line(c,[(56,57),(60,61),(68,52)],'G',3)
    c.outline();return c


def frame_lay(f,n):
    c=Canvas();t=f/n
    # Hands lay a folded cloth flat across a table.
    c.rect(6,48,68,8,'H');c.rect(10,56,6,18,'T');c.rect(64,56,6,18,'T');w=22+round(38*min(1,t*1.4));x=40-w//2;poly(c,[(x,30),(x+w,30),(x+w,50),(x,50)],'P');poly(c,[(x,42),(x+w,42),(x+w,50),(x,50)],'p');line(c,[(x+3,33),(x+w-3,33)],'M',2);c.rect(max(3,x-7),28,10,12,'S');c.rect(min(67,x+w-3),28,10,12,'E');c.outline();return c


def frame_lie(f,n):
    c=Canvas();t=f/n
    # A person changes from an upright seated position to lying down on a mat.
    c.rect(5,65,70,9,'C');a=min(1,t*1.5)*pi/2;hx=47-round(29*sin(a));hy=25+round(27*(1-cos(a)));line(c,[(47,58),(hx+4,hy+10)],'G',14);c.rect(hx-9,hy-8,20,18,'S');c.rect(hx-9,hy-8,20,5,'H');c.rect(hx-4,hy,3,3,'K');c.rect(hx+4,hy,3,3,'K');line(c,[(47,58),(59,58),(70,59)],'D',9);line(c,[(hx+7,hy+12),(hx+18,hy+18)],'S',5);c.outline();return c


def frame_spread(f,n):
    c=Canvas();t=f/n
    # A knife spreads a widening layer of jam across a slice of toast.
    poly(c,[(9,23),(15,14),(30,10),(50,10),(65,14),(71,23),(65,34),(65,72),(15,72),(15,34)],'H');poly(c,[(15,24),(20,19),(31,15),(49,15),(60,19),(65,24),(60,35),(60,67),(20,67),(20,35)],'Y');w=12+round(29*min(1,t*1.4));c.rect(22,35,w,24,'R');c.rect(24,37,max(1,w-4),5,'M');x=22+w;line(c,[(x-8,57),(x+6,30)],'N',6);line(c,[(x+6,30),(min(75,x+15),13)],'H',8);c.outline();return c


def frame_shut(f,n):
    c=Canvas();t=f/n
    # Two window shutters swing together to conceal an illuminated window.
    c.rect(9,9,62,62,'T');c.rect(15,15,50,50,'C');c.rect(37,15,6,50,'W');c.rect(15,37,50,6,'W');w=6+round(19*min(1,t*1.5));c.rect(15,15,w,50,'G');c.rect(65-w,15,w,50,'G')
    for y in range(19,63,7):c.rect(16,y,max(1,w-2),3,'g');c.rect(66-w,y,max(1,w-2),3,'g')
    if w>16:c.rect(12+w,37,3,6,'Y');c.rect(65-w,37,3,6,'Y')
    c.outline();return c

ACTIONS_PHYSICAL_REMAINING={
 'bury':(frame_bury,'A bulb is placed into a hole and progressively covered with soil.'),
 'destroy':(frame_destroy,'An initially complete wooden structure collapses into disconnected fragments.'),
 'escape':(frame_escape,'A bird leaves its cage through an open door.'),
 'stick':(frame_stick,'An adhesive tape strip secures a note to a wall.'),
 'lay':(frame_lay,'Two hands lay a folded cloth flat across a table.'),
 'lie':(frame_lie,'A person moves from sitting to lying horizontally, using the estirar-se sense.'),
 'spread':(frame_spread,'A knife distributes jam across the surface of a slice of toast.'),
 'shut':(frame_shut,'Two window shutters move together until the opening is closed.'),
}
