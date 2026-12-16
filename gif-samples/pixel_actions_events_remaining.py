"""Individual life events, persistence and transitions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_born(f,n):
    c=Canvas();t=f/n
    # A chick emerges from its eggshell: a non-graphic illustration of birth.
    c.rect(6,69,68,5,'G');d=round(14*min(1,t*1.5));poly(c,[(18,48),(17,33),(23,19),(34,11),(46,11),(57,19),(63,33),(62,48),(54,62),(26,62)],'L');poly(c,[(18,47),(26,40),(33,49),(40,42),(48,49),(56,41),(62,47),(59,59),(50,67),(30,67),(21,59)],'W');poly(c,[(27,40-d),(28,29-d),(36,24-d),(47,26-d),(53,34-d),(50,44-d),(36,47-d)],'Y');c.rect(44,31-d,4,4,'K');poly(c,[(52,33-d),(61,37-d),(52,41-d)],'O');poly(c,[(18,33),(23,19),(34,11),(46,11),(57,19),(63,33),(56,37),(48,30),(40,37),(32,30),(25,37)],'L') if t<.25 else None;c.outline();return c


def frame_live(f,n):
    c=Canvas();t=f/n
    # Ordinary daily life in an occupied home, with a resident moving inside.
    c.rect(10,30,60,43,'T');poly(c,[(5,30),(40,5),(75,30)],'R');c.rect(17,35,46,34,'L');c.rect(22,39,14,13,'C');c.rect(22,45,14,2,'W');c.rect(28,39,2,13,'W');c.rect(43,38,17,29,'H');c.rect(45,40,13,25,'Y');x=22+round(10*sin(t*2*pi));c.rect(x,54,9,10,'E');c.rect(x,54,9,3,'h');c.rect(x-1,64,11,8,'B');c.rect(7,73,66,3,'G');c.outline();return c


def frame_die(f,n):
    c=Canvas();t=f/n
    # A living flower wilts and its petals fall; no disturbing imagery.
    c.rect(5,70,70,5,'T');poly(c,[(25,55),(55,55),(51,73),(29,73)],'O');c.rect(23,53,34,5,'o');u=min(1,t*1.4);x=40+round(15*u);y=20+round(25*u);line(c,[(40,54),(40,40),(x,y)],'G' if t<.5 else 'H',3);poly(c,[(40,45),(27,34),(25,39),(33,46)],'g' if t<.5 else 'T');poly(c,[(40,42),(48,34),(52,38),(46,43)],'g' if t<.5 else 'T')
    for i in range(5):
        a=i*2*pi/5;px=x+round(8*cos(a));py=y+round(8*sin(a));py+=round(18*max(0,u-.4)) if i<2 else 0;c.rect(px-4,py-4,9,9,'M' if t<.5 else 'T')
    c.rect(x-4,y-4,9,9,'Y' if t<.5 else 'H');c.outline();return c


def frame_remain(f,n):
    c=Canvas();t=f/n
    # Objects are taken away from a shelf, leaving one object remaining.
    c.rect(6,49,68,9,'H');c.rect(10,58,5,16,'T');c.rect(65,58,5,16,'T')
    for i,(x,col) in enumerate(((15,'R'),(34,'B'),(53,'G'))):
        d=round(26*min(1,max(0,t*2-i*.45))) if i<2 else 0
        if d<25:c.rect(x,25-d,13,24,col);c.rect(x+3,28-d,7,5,'W')
    if t>.7:line(c,[(49,18),(70,18)],'O',2);line(c,[(49,18),(49,22)],'O',2);line(c,[(70,18),(70,22)],'O',2)
    c.outline();return c


def frame_stay(f,n):
    c=Canvas();t=f/n
    # A person stays in place while companions walk away.
    c.rect(5,69,70,6,'T')
    for i,(sx,skin,hair,shirt) in enumerate(((15,'S','H','G'),(39,'E','h','B'),(57,'S','A','P'))):
        x=sx if i==0 else sx+round(10*min(1,t*1.5));d=round(3*sin(t*6*pi)) if i else 0;c.rect(x-5,24,12,15,skin);c.rect(x-5,24,12,4,hair);c.rect(x+3,30,3,3,'K');c.rect(x-6,39,14,17,shirt);line(c,[(x-3,56),(x-4+d,68)],'D',4);line(c,[(x+5,56),(x+6-d,68)],'D',4)
    c.rect(6,72,19,3,'O');c.outline();return c


def frame_quit(f,n):
    c=Canvas();t=f/n
    # A worker removes their badge and leaves their workstation.
    c.rect(6,39,36,7,'T');c.rect(10,46,5,28,'H');c.rect(33,46,5,28,'H');c.rect(10,17,28,21,'D');c.rect(13,20,22,15,'C');c.rect(21,35,6,6,'N');c.rect(18,39,12,3,'N');c.rect(18,46,12,9,'Y');c.rect(20,48,8,2,'D');x=49+round(13*min(1,t*1.5));d=round(3*sin(t*6*pi));c.rect(x-6,20,14,17,'E');c.rect(x-6,20,14,4,'h');c.rect(x+3,27,3,3,'K');c.rect(x-7,37,16,19,'P');line(c,[(x-4,55),(x-6+d,70)],'D',4);line(c,[(x+5,55),(x+9-d,70)],'D',4);c.outline();return c


def frame_happen(f,n):
    c=Canvas();t=f/n
    # An unexpected everyday event occurs: a ball knocks a cup off a table.
    c.rect(32,40,43,7,'T');c.rect(36,47,5,27,'H');c.rect(66,47,5,27,'H');x=12+round(39*min(1,t*2));y=29;c.rect(x-7,y-7,14,14,'B');c.rect(x-3,y-5,5,4,'C');u=min(1,max(0,t-.4)*1.8);xx=53+round(12*u);yy=23+round(38*u);poly(c,[(xx-7,yy),(xx+7,yy),(xx+5,yy+15),(xx-5,yy+15)],'W');line(c,[(xx+7,yy+4),(xx+11,yy+4),(xx+11,yy+10),(xx+6,yy+10)],'N',2);c.outline();return c


def frame_occur(f,n):
    c=Canvas();t=f/n
    # A lightning event occurs at one specific moment during a storm.
    poly(c,[(10,26),(8,18),(15,11),(25,11),(31,5),(44,5),(53,11),(66,12),(73,21),(69,29),(15,29)],'D');c.rect(6,69,68,5,'G');poly(c,[(11,69),(21,55),(31,69)],'g');poly(c,[(46,69),(59,51),(72,69)],'g')
    if .25<t<.7:poly(c,[(38,25),(54,25),(44,40),(52,40),(31,62),(37,44),(29,44)],'Y')
    for i,x in enumerate((16,27,58,68)):
        y=33+int((t*32+i*5)%27);line(c,[(x,y),(x-3,y+6)],'B',2)
    c.outline();return c

ACTIONS_EVENTS_REMAINING={
 'born':(frame_born,'A chick emerges from its eggshell as a non-graphic depiction of birth.'),
 'live':(frame_live,'A resident goes about ordinary daily life at home.'),
 'die':(frame_die,'A living flower wilts and loses petals, depicting death without graphic imagery.'),
 'remain':(frame_remain,'Two objects are removed from a shelf while one remains.'),
 'stay':(frame_stay,'One person stays in place while companions walk away.'),
 'quit':(frame_quit,'A worker leaves their badge at a workstation and walks away.'),
 'happen':(frame_happen,'An unexpected everyday event happens when a ball knocks a cup off a table.'),
 'occur':(frame_occur,'A lightning event occurs at a specific moment in a storm.'),
}
