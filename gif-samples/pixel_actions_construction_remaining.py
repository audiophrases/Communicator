"""Individual construction, organization and manipulation actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_combine(f,n):
    c=Canvas();t=f/n
    # Two complementary puzzle pieces move together to form one complete square.
    d=round(13*(1-min(1,t*1.5)));poly(c,[(13-d,20),(39-d,20),(39-d,30),(47-d,30),(47-d,42),(39-d,42),(39-d,60),(13-d,60)],'B');poly(c,[(39+d,20),(65+d,20),(65+d,60),(39+d,60),(39+d,42),(47+d,42),(47+d,30),(39+d,30)],'Y');line(c,[(17-d,24),(35-d,24)],'C',3);line(c,[(43+d,24),(61+d,24)],'L',3)
    if t>.7:line(c,[(32,67),(38,73),(50,64)],'G',3)
    c.outline();return c


def frame_connect(f,n):
    c=Canvas();t=f/n
    # Two matching low-voltage cable connectors slide together.
    d=round(15*(1-min(1,t*1.5)));line(c,[(4,55),(15,55),(15,40),(23-d,40)],'D',5);line(c,[(76,24),(65,24),(65,40),(57+d,40)],'D',5);c.rect(18-d,28,21,24,'B');c.rect(38-d,32,8,5,'N');c.rect(38-d,43,8,5,'N');c.rect(46+d,28,16,24,'O');c.rect(46+d,32,5,5,'D');c.rect(46+d,43,5,5,'D');c.rect(22-d,31,9,3,'C');c.rect(54+d,31,5,3,'Y')
    if t>.65:poly(c,[(42,6),(34,19),(41,19),(37,27),(51,13),(44,13),(48,6)],'Y')
    c.outline();return c


def frame_create(f,n):
    c=Canvas();t=f/n
    # A potter shapes a new ceramic vessel from a lump of clay.
    c.rect(8,63,64,7,'N');c.rect(15,70,50,5,'D');h=12+round(31*min(1,t*1.5));top=63-h;w=24+round(5*sin(t*pi));poly(c,[(40-w,63),(40-w+3,top+9),(31,top),(49,top),(40+w-3,top+9),(40+w,63)],'T');c.rect(32,top,16,5,'H');line(c,[(25,top+12),(23,top+23),(25,58)],'L',3);line(c,[(55,top+12),(57,top+23),(55,58)],'H',2)
    poly(c,[(4,23),(15,23),(25,top+9),(22,top+20),(13,top+14),(4,36)],'S');poly(c,[(76,23),(65,23),(55,top+9),(58,top+20),(67,top+14),(76,36)],'E');c.outline();return c


def frame_sort(f,n):
    c=Canvas();t=f/n
    # Mixed coloured objects are sorted into matching containers.
    for i,col in enumerate(('R','B','G')):
        x=6+i*23;c.rect(x,49,22,25,'N');c.rect(x+2,51,18,21,'W');c.rect(x+2,67,18,5,col)
    for i,(sx,sy,col,group) in enumerate(((15,12,'G',2),(39,10,'R',0),(64,15,'B',1),(13,29,'B',1),(39,29,'G',2),(64,29,'R',0))):
        u=min(1,max(0,t*2-i*.13));tx=12+group*23+(i%2)*7;ty=57+(i//3)*6;x=round(sx+(tx-sx)*u);y=round(sy+(ty-sy)*u);c.rect(x-4,y-4,9,9,col);c.rect(x-3,y-3,6,2,'L')
    c.outline();return c


def frame_arrange(f,n):
    c=Canvas();t=f/n
    # Separate flowers are repositioned into a balanced bouquet in a vase.
    poly(c,[(24,43),(56,43),(53,53),(57,68),(50,74),(30,74),(23,68),(27,53)],'C');c.rect(24,43,32,5,'B')
    for i,(sx,sy,ex,ey,col) in enumerate(((9,17,26,17,'R'),(39,7,40,9,'Y'),(70,23,54,18,'M'))):
        u=min(1,t*1.4);x=round(sx+(ex-sx)*u);y=round(sy+(ey-sy)*u);line(c,[(40,48),(x,y+5)],'G',3)
        for k in range(5):a=k*2*pi/5;xx=x+round(5*cos(a));yy=y+round(5*sin(a));c.rect(xx-3,yy-3,7,7,col)
        c.rect(x-2,y-2,5,5,'Y' if col!='Y' else 'O')
    c.outline();return c


def frame_organise(f,n):
    c=Canvas();t=f/n
    # Scattered papers become orderly stacks in a labelled filing cabinet.
    c.rect(6,8,68,66,'D');c.rect(10,12,60,58,'N');c.rect(13,15,54,13,'B');c.rect(33,19,14,4,'W');c.rect(13,31,54,35,'K');c.rect(16,60,48,7,'T')
    for i,col in enumerate(('R','G','Y','P')):
        u=min(1,max(0,t*1.8-i*.15));sx=10+i*14;sy=33+(i%2)*12;tx=17+i*12;ty=37;x=round(sx+(tx-sx)*u);y=round(sy+(ty-sy)*u);c.rect(x,y,11,23,col);c.rect(x+2,y+3,7,5,'W');c.rect(x+3,y+17,5,3,'D')
    c.outline();return c


def frame_contain(f,n):
    c=Canvas();t=f/n
    # Several separate objects remain inside the visible boundaries of a transparent jar.
    poly(c,[(18,17),(62,17),(62,27),(69,34),(69,65),(61,74),(19,74),(11,65),(11,34),(18,27)],'C');poly(c,[(22,22),(58,22),(58,29),(65,37),(65,64),(59,70),(21,70),(15,64),(15,37),(22,29)],'W');c.rect(16,10,48,12,'D');c.rect(19,12,42,5,'N')
    for i,(x,y,col) in enumerate(((25,51,'R'),(47,54,'G'),(34,39,'Y'))):d=round(2*sin(t*2*pi+i));poly(c,[(x-7,y+d),(x-4,y-6+d),(x+4,y-6+d),(x+7,y+d),(x+4,y+6+d),(x-4,y+6+d)],col)
    line(c,[(17,36),(17,63)],'C',2);line(c,[(63,38),(63,63)],'N',2);c.outline();return c


def frame_include(f,n):
    c=Canvas();t=f/n
    # An additional member joins an explicitly bounded group.
    c.rect(6,12,51,60,'N');c.rect(9,15,45,54,'L')
    for x,y,col in ((20,28,'B'),(42,28,'G'),(20,54,'P')):
        c.rect(x-5,y-10,11,11,'S');c.rect(x-5,y-10,11,3,'H');c.rect(x-7,y+1,15,15,col)
    u=min(1,t*1.4);x=round(68-26*u);y=54;c.rect(x-5,y-10,11,11,'E');c.rect(x-5,y-10,11,3,'h');c.rect(x-7,y+1,15,15,'R')
    if t>.65:line(c,[(60,22),(65,27),(74,17)],'G',3)
    c.outline();return c

ACTIONS_CONSTRUCTION_REMAINING={
 'combine':(frame_combine,'Two complementary puzzle pieces join to make a complete square.'),
 'connect':(frame_connect,'Two matching cable connectors move together to establish a connection.'),
 'create':(frame_create,'A potter shapes an entirely new ceramic vessel from clay.'),
 'sort':(frame_sort,'Mixed objects move into containers matching their respective colours.'),
 'arrange':(frame_arrange,'Separate flowers are repositioned to form a balanced bouquet.'),
 'organise':(frame_organise,'Disordered documents become orderly files inside a filing cabinet.'),
 'contain':(frame_contain,'Several objects are visibly contained inside the boundaries of a closed transparent jar.'),
 'include':(frame_include,'An additional person joins a bounded group of three existing members.'),
}
