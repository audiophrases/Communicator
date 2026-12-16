"""Physical actions with explicit articulated poses rather than generic motion."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly, line
from pixel_core_movement import progress
from math import sin, pi


def actor(c,x,y,legs,arms,lean=0,shirt='G',shadow='g'):
    # Hip-centred articulated profile. Knees, feet, elbows and hands are connected.
    for knee,foot,col in [(legs[0],legs[1],'n'),(legs[2],legs[3],'K')]:
        line(c,[(x,y),(x+knee[0],y+knee[1]),(x+foot[0],y+foot[1])],col,6)
        c.rect(x+foot[0]-2,y+foot[1]-2,8,4,'K')
    elbow,hand=arms[0],arms[1]
    line(c,[(x+lean,y-12),(x+elbow[0],y+elbow[1]),(x+hand[0],y+hand[1])],'s',5)
    poly(c,[(x-7+lean,y-18),(x+7+lean,y-18),(x+7,y),(x-7,y)],shirt)
    line(c,[(x-6+lean,y-15),(x-6,y-2)],shadow,3)
    hx=x+lean;hy=y-39
    poly(c,[(hx-8,hy+3),(hx+7,hy+3),(hx+10,hy+7),(hx+10,hy+13),(hx+13,hy+14),(hx+13,hy+17),(hx+7,hy+17),(hx+7,hy+21),(hx-7,hy+21),(hx-10,hy+14),(hx-10,hy+7)],'S')
    poly(c,[(hx-10,hy+2),(hx+6,hy),(hx+11,hy+4),(hx+10,hy+8),(hx-3,hy+8),(hx-3,hy+14),(hx-10,hy+14)],'h')
    c.rect(hx+5,hy+10,3,3,'K');c.rect(hx+7,hy+17,4,1,'K')
    elbow,hand=arms[2],arms[3]
    line(c,[(x+lean+3,y-12),(x+elbow[0],y+elbow[1]),(x+hand[0],y+hand[1])],'s',6)
    line(c,[(x+lean+3,y-12),(x+elbow[0],y+elbow[1]),(x+hand[0],y+hand[1])],'S',4)


def ground(c):c.rect(4,74,72,3,'n')


def frame_walk(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.1,.84);x=round(19+39*p);y=50
    s=round(9*sin(p*4*pi));a=round(s*.65)
    actor(c,x,y,((s//2,11),(s,22),(-s//2,11),(-s,22)),((-a,-3),(-a-3,4),(a,-3),(a+3,4)))
    c.outline();return c


def frame_run(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.1,.76);x=round(16+42*p)
    s=sin(p*6*pi);d=1 if s>=0 else -1
    y=48-round(5*abs(s));stride=round(7+5*abs(s))
    actor(c,x,y,((d*5,10),(d*stride,21),(-d*9,8),(-d*(stride+5),14)),((-d*9,-4),(-d*13,-11),(d*8,-3),(d*13,-10)),lean=4,shirt='B',shadow='b')
    if .15<t<.76:
        for yy in (30,39,48):
            c.rect(max(2,x-25),yy,10,2,'O')
    c.outline();return c


def frame_jump(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.15,.78)
    lift=round(10*4*p*(1-p));y=51-lift
    crouch=round(4*max(0,1-abs(t-.12)*9))
    if lift>3:
        actor(c,37,y,((8,9),(3,17),(-7,10),(-11,18)),((-9,-15),(-13,-23),(9,-14),(13,-24)),shirt='P',shadow='p')
        poly(c,[(64,45),(64,26),(59,26),(68,15),(77,26),(72,26),(72,45)],'O')
    else:
        actor(c,37,y+crouch,((3,10),(4,21-crouch),(-3,10),(-4,21-crouch)),((-7,-3),(-7,4),(8,-3),(10,4)),shirt='P',shadow='p')
    c.outline();return c


def chair(c):
    c.rect(18,30,6,36,'t');c.rect(18,30,23,7,'T');c.rect(18,55,33,6,'T')
    c.rect(20,61,5,12,'t');c.rect(45,61,5,12,'t')


def posture(f,n,sitting):
    t=f/n;c=Canvas();ground(c);chair(c)
    p=progress(t,.12,.66)
    if not sitting:p=1-p
    x=round(59-23*p);y=round(50+3*p)
    knee=round(3+17*p);foot=round(4+17*p)
    actor(c,x,y,((knee,round(10-7*p)),(foot,72-y),(-2+round(17*p),round(10-6*p)),(1+round(17*p),72-y)),((-5,-3),(-7,3),(7,-4),(9,2)),shirt='G',shadow='g')
    c.outline();return c


def frame_sit(f,n):return posture(f,n,True)
def frame_stand(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.02,.36)
    # The sustained upright posture is the meaning; the initial rise is only context.
    y=round(54-4*p);knee=round(13-10*p);foot=round(14-10*p)
    actor(c,37,y,((knee,round(4+6*p)),(foot,72-y),(-2,10),(-3,72-y)),((-5,-3),(-7,4),(7,-4),(9,4)),shirt='B',shadow='b')
    poly(c,[(62,50),(62,32),(57,32),(66,21),(75,32),(70,32),(70,50)],'O')
    c.outline();return c


def frame_sleep(f,n):
    t=f/n;c=Canvas()
    c.rect(4,29,6,44,'T');c.rect(7,61,68,6,'T');c.rect(69,50,6,23,'T')
    c.rect(10,45,58,16,'W');c.rect(11,38,25,13,'N');c.rect(13,40,21,9,'W')
    poly(c,[(14,33),(28,33),(34,39),(34,49),(28,54),(15,54),(11,49),(11,39)],'S')
    poly(c,[(13,32),(28,32),(34,36),(34,39),(19,39),(19,48),(11,48),(11,37)],'A')
    line(c,[(23,44),(28,44)],'K',2)
    c.rect(29,48,4,1,'K')
    lift=round(2*max(0,sin(t*2*pi)))
    poly(c,[(34,43-lift),(55,40-lift),(67,45),(68,61),(34,61)],'B')
    line(c,[(35,48),(66,48)],'b',2)
    # Sleep convention, not a word label: rising Z glyphs.
    for i,(xx,yy) in enumerate(((39,26),(50,15),(62,3))):
        if t>=i*.16:
            line(c,[(xx,yy),(xx+8,yy),(xx,yy+8),(xx+8,yy+8)],'P',2)
    c.outline();return c


ACTION_LOCOMOTION={
 'walk':(frame_walk,'A profile character walks with alternating connected steps along the ground.'),
 'run':(frame_run,'A forward-leaning character runs with a wider stride, bent arms and motion trails.'),
 'jump':(frame_jump,'A stationary character bends, rises off the ground and lands, with an upward cue.'),
 'sit':(frame_sit,'A standing character bends the knees and lowers onto a chair, holding the seated position.'),
 'stand':(frame_stand,'A character straightens their knees and holds a stable upright standing posture beside an upward cue.'),
 'sleep':(frame_sleep,'A character lies in bed with closed eyes, gently breathing under a blanket.'),
}
