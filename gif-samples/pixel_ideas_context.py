"""Individually authored contextual and descriptive concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_appearance(f,n):
    c=Canvas();t=f/n
    # A person changes their outward appearance by putting on glasses.
    poly(c,[(18,73),(22,49),(58,49),(62,73)],'P');poly(c,[(22,18),(30,8),(50,8),(58,18),(56,39),(48,49),(32,49),(24,39)],'S');poly(c,[(22,18),(25,9),(43,5),(56,12),(59,24),(49,20),(36,15),(24,26)],'H');c.rect(30,27,4,4,'D');c.rect(46,27,4,4,'D');line(c,[(34,40),(40,43),(46,40)],'H',2);u=min(1,t*1.35);d=round(21*(1-u));y=23+d
    for x in (26,43):line(c,[(x,y),(x+12,y),(x+12,y+11),(x,y+11),(x,y)],'D',2)
    line(c,[(38,y+4),(43,y+4)],'D',2);line(c,[(59,59),(64,44),(57,y+6)],'S',4);c.outline();return c


def frame_background(f,n):
    c=Canvas();t=f/n
    # A landscape remains behind a moving foreground figure.
    c.rect(6,7,68,66,'C');poly(c,[(6,49),(24,17),(39,40),(54,13),(74,45),(74,60),(6,60)],'N');poly(c,[(16,31),(24,17),(32,31),(24,27)],'W');poly(c,[(46,26),(54,13),(62,26),(54,22)],'W');c.rect(6,53,68,20,'G');d=round(10*sin(t*2*pi));x=40+d;c.rect(x-7,35,15,16,'E');c.rect(x-7,35,15,5,'h');c.rect(x-10,51,21,13,'R');c.rect(x-7,64,6,9,'D');c.rect(x+2,64,6,9,'D');line(c,[(8,11),(8,7),(72,7),(72,11)],'Y',2);c.outline();return c


def frame_setting(f,n):
    c=Canvas();t=f/n
    # Theatre scenery changes from a forest to a town while the actor remains.
    c.rect(7,8,66,59,'C');k=int(t*2)%2
    if k==0:
        c.rect(7,45,66,22,'G');
        for x,y in ((17,17),(58,20)):
            c.rect(x-2,y+20,5,25,'H');poly(c,[(x,y),(x-12,y+23),(x+12,y+23)],'g')
    else:
        c.rect(7,45,66,22,'N');c.rect(12,21,20,27,'T');poly(c,[(9,21),(22,10),(35,21)],'R');c.rect(19,34,7,14,'H');c.rect(52,15,17,33,'N');c.rect(56,20,4,5,'Y');c.rect(63,20,4,5,'Y');c.rect(56,31,4,5,'Y');c.rect(63,31,4,5,'Y')
    c.rect(6,7,7,66,'r');c.rect(67,7,7,66,'r');c.rect(6,7,68,6,'R');c.rect(6,67,68,6,'H');c.rect(34,32,13,14,'S');c.rect(34,32,13,4,'H');c.rect(31,46,19,14,'B');c.rect(34,60,6,7,'D');c.rect(42,60,6,7,'D');c.outline();return c


def frame_context(f,n):
    c=Canvas();t=f/n
    # The same word-sized image gains a different meaning through surrounding objects.
    c.rect(6,8,32,64,'L');c.rect(42,8,32,64,'L');k=int(t*2)%2
    # A mouse in an animal setting versus a computer setting.
    c.rect(8,51,28,17,'T');c.rect(10,55,9,10,'Y');c.rect(13,57,2,2,'T');c.rect(15,62,2,2,'T');poly(c,[(18,39),(22,29),(31,31),(35,40),(31,47),(21,47)],'N');c.rect(20,25,5,7,'N');c.rect(30,27,5,7,'N');c.rect(30,36,2,2,'D');line(c,[(18,42),(13,44),(10,40)],'N',2);c.rect(46,15,23,17,'D');c.rect(49,18,17,11,'C');c.rect(55,32,5,5,'D');c.rect(49,37,17,3,'D');poly(c,[(51,48),(64,48),(68,54),(68,63),(64,68),(51,68),(47,63),(47,54)],'N');line(c,[(57,49),(57,56)],'D',2);line(c,[(57,48),(57,42),(64,40)],'D',1);x=6+36*k;line(c,[(x,8),(x+32,8),(x+32,72),(x,72),(x,8)],'O',2);c.outline();return c


def frame_atmosphere(f,n):
    c=Canvas();t=f/n
    # Warm lamps and softly glowing lights create a welcoming room atmosphere.
    c.rect(6,8,68,65,'p');c.rect(6,55,68,18,'T');c.rect(14,32,44,25,'B');c.rect(10,43,9,17,'b');c.rect(54,43,9,17,'b');c.rect(19,46,35,11,'N');c.rect(22,35,13,11,'Y');c.rect(38,35,13,11,'M');c.rect(65,32,3,28,'H');poly(c,[(58,18),(71,18),(75,34),(54,34)],'Y');line(c,[(8,15),(25,21),(42,21),(60,14)],'H',1)
    for i,(x,y) in enumerate(((12,17),(23,21),(34,22),(45,20),(56,16))):
        col='Y' if int(t*6+i)%3 else 'W';c.rect(x-2,y,4,5,col)
    c.outline();return c


def frame_situation(f,n):
    c=Canvas();t=f/n
    # A traveller waits at a bus stop as rain falls and the bus approaches.
    c.rect(6,7,68,66,'N');c.rect(6,56,68,17,'D');c.rect(8,12,4,44,'H');c.rect(6,12,16,12,'B');c.rect(10,15,8,6,'W');c.rect(23,31,13,14,'E');c.rect(23,31,13,4,'h');c.rect(20,45,19,11,'G');c.rect(22,56,6,11,'D');c.rect(32,56,6,11,'D');poly(c,[(12,29),(17,20),(29,16),(41,20),(46,29)],'R');line(c,[(29,29),(29,45)],'H',2);x=61-round(16*min(1,t*1.35));c.rect(x,39,19,21,'Y');c.rect(x+3,42,13,9,'C');c.rect(x+3,59,5,7,'K');c.rect(x+12,59,5,7,'K');
    for i in range(6):
        xx=8+i*12;yy=9+int((t*35+i*8)%25);line(c,[(xx,yy),(xx-2,yy+5)],'C',1)
    c.outline();return c


def frame_occasion(f,n):
    c=Canvas();t=f/n
    # A particular calendar date is associated with a birthday celebration.
    c.rect(7,7,31,34,'W');c.rect(7,7,31,7,'B');
    for i in range(4):
        for j in range(3):c.rect(11+i*6,18+j*6,4,4,'M' if (i,j)==(2,1) else 'N')
    line(c,[(25,24),(43,24)],'O',2);poly(c,[(40,20),(47,24),(40,28)],'O');c.rect(43,41,29,25,'T');c.rect(43,41,29,6,'M');c.rect(42,64,31,4,'W');c.rect(49,30,3,11,'B');c.rect(57,30,3,11,'G');c.rect(65,30,3,11,'P');d=round(2*sin(t*4*pi));
    for x in (50,58,66):poly(c,[(x,22+d),(x-3,27),(x,30),(x+3,27)],'Y')
    c.outline();return c


def frame_view(f,n):
    c=Canvas();t=f/n
    # An opening window reveals an expansive landscape view.
    c.rect(8,8,64,64,'T');c.rect(13,13,54,54,'C');poly(c,[(13,53),(28,24),(40,43),(54,19),(67,49),(67,67),(13,67)],'N');poly(c,[(47,31),(54,19),(61,31),(54,27)],'W');poly(c,[(13,55),(26,48),(41,58),(55,48),(67,54),(67,67),(13,67)],'G');c.rect(57,16,7,7,'Y');u=min(1,t*1.35);w=round(25*(1-u));
    if w>0:
        c.rect(13,13,w,54,'B');c.rect(67-w,13,w,54,'B');c.rect(13+w-3,13,3,54,'b');c.rect(67-w,13,3,54,'b')
    c.outline();return c

IDEAS_CONTEXT={
 'appearance':(frame_appearance,'A person changes their outward appearance by putting on glasses.'),
 'background':(frame_background,'A landscape remains behind a moving foreground figure.'),
 'setting':(frame_setting,'The surrounding theatre scenery changes while an actor remains on stage.'),
 'context':(frame_context,'Animal and computer surroundings distinguish two meanings of mouse.'),
 'atmosphere':(frame_atmosphere,'Warm lighting creates a welcoming room atmosphere.'),
 'situation':(frame_situation,'A traveller waits for an approaching bus in the rain.'),
 'occasion':(frame_occasion,'A particular calendar date is associated with a birthday celebration.'),
 'view':(frame_view,'An opening window reveals a landscape view.'),
}
