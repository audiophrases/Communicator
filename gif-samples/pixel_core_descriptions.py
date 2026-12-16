"""Core emotional and physical descriptions, designed in contrasting pairs."""
from generate_pixel_direct import Canvas, draw_portrait
from pixel_core_actions import poly, line
from pixel_core_mental import smile


def sparkle(c,x,y,col='Y'):
    poly(c,[(x,y-5),(x+2,y-2),(x+5,y),(x+2,y+2),(x,y+5),(x-2,y+2),(x-5,y),(x-2,y-2)],col)


def frame_happy(f,n):
    t=f/n;c=Canvas()
    y=round(13-2*max(0,1-abs(t-.42)*5))
    draw_portrait(c,40,y,shirt='G',shirt_sh='g',hair='A',hair_style='girl_bob',expr='happy')
    # Broad smile with upturned corners; joyful raised arms.
    c.rect(29,y+21,22,10,'S')
    poly(c,[(29,y+22),(34,y+24),(46,y+24),(51,y+22),(48,y+29),(40,y+32),(32,y+29)],'K')
    c.rect(34,y+24,12,3,'W')
    line(c,[(18,y+47),(9,y+37),(9,y+23)],'s',8)
    line(c,[(18,y+47),(9,y+37),(9,y+23)],'S',6)
    line(c,[(62,y+47),(71,y+37),(71,y+23)],'s',8)
    line(c,[(62,y+47),(71,y+37),(71,y+23)],'S',6)
    for x,yy in ((11,9),(68,10),(40,3)):
        if .2<t<.8:sparkle(c,x,yy)
    c.outline();return c


def frame_tired(f,n):
    t=f/n;c=Canvas()
    y=13+round(4*max(0,1-abs(t-.48)*3))
    draw_portrait(c,37,y,shirt='P',shirt_sh='p',hair='h',skin='E',skin_sh='e',expr='neutral')
    # Heavy eyelids, under-eye shadows and a slow yawn; the person stays awake.
    for x in (24,42):
        c.rect(x,y+9,10,7,'E');c.rect(x,y+14,10,2,'K');c.rect(x+1,y+17,8,2,'e')
    c.rect(30,y+22,15,11,'E')
    if .25<=t<.70:
        poly(c,[(34,y+22),(41,y+22),(44,y+26),(41,y+32),(34,y+32),(31,y+26)],'K')
        c.rect(34,y+29,7,2,'R')
    else: c.rect(33,y+26,9,2,'K')
    # Low battery reinforces exhaustion, not sleep.
    c.rect(61,5,14,24,'n');c.rect(65,2,6,3,'n');c.rect(63,7,10,20,'W');c.rect(64,22,8,4,'R')
    c.outline();return c


def thermometer(c,x,y,hot):
    c.rect(x+4,y,8,31,'W');c.rect(x+6,y+2,4,27,'N')
    poly(c,[(x+4,y+25),(x+11,y+25),(x+15,y+29),(x+15,y+35),(x+11,y+39),(x+4,y+39),(x,y+35),(x,y+29)],'R' if hot else 'B')
    c.rect(x+6,y+(4 if hot else 24),4,30-(4 if hot else 24),'R' if hot else 'B')
    for yy in (6,13,20):c.rect(x+12,y+yy,4,1,'n')


def frame_hot(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,30,18,shirt='R',shirt_sh='r',hair='h',skin='E',skin_sh='e',expr='neutral')
    c.rect(15,35,7,3,'R');c.rect(37,35,7,3,'R')
    thermometer(c,61,37,True)
    # Sun plus beads of sweat.
    poly(c,[(61,4),(70,4),(76,10),(76,19),(70,25),(61,25),(55,19),(55,10)],'Y')
    for a,b in [((65,0),(65,3)),((79,14),(77,14)),((52,14),(54,14)),((65,26),(65,30)),((55,3),(58,6)),((75,24),(78,27))]:line(c,[a,b],'O',2)
    y=25+round(12*max(0,min(1,(t-.15)/.65)))
    poly(c,[(49,y),(45,y+7),(46,y+10),(51,y+10),(53,y+7)],'C')
    c.outline();return c


def frame_cold(f,n):
    t=f/n;c=Canvas()
    x=30+(1 if f%4<2 else -1)
    draw_portrait(c,x,18,shirt='B',shirt_sh='b',hair='h',expr='neutral')
    thermometer(c,61,37,False)
    # Snowflake and shivering, with a scarf and crossed arms.
    for a,b in [((65,2),(65,29)),((52,15),(78,15)),((55,5),(75,25)),((55,25),(75,5))]:line(c,[a,b],'B',2)
    c.rect(x-14,48,28,8,'P');c.rect(x+8,55,7,17,'p')
    line(c,[(x-18,65),(x+10,58)],'s',7);line(c,[(x+18,65),(x-10,58)],'S',7)
    c.outline();return c


def sized_ball(c,cx,cy,r,col):
    poly(c,[(cx-r//2,cy-r),(cx+r//2,cy-r),(cx+r,cy-r//2),(cx+r,cy+r//2),(cx+r//2,cy+r),(cx-r//2,cy+r),(cx-r,cy+r//2),(cx-r,cy-r//2)],col)
    c.rect(cx-r//2,cy-r//2,max(2,r//4),max(2,r//3),'W')


def size_compare(f,n,big):
    t=f/n;c=Canvas()
    # Identical type and colour, different sizes; arrow singles out the intended referent.
    sized_ball(c,28,45,22,'B');sized_ball(c,65,57,9,'B')
    c.rect(4,70,72,2,'n')
    x,y=(28,7) if big else (65,31)
    y+=2 if .25<t<.75 else 0
    poly(c,[(x-3,y),(x+3,y),(x+3,y+8),(x+8,y+8),(x,y+17),(x-8,y+8),(x-3,y+8)],'O')
    c.outline();return c


def frame_big(f,n):return size_compare(f,n,True)
def frame_small(f,n):return size_compare(f,n,False)

CORE_DESCRIPTIONS={
 'happy':(frame_happy,'A joyful character smiles broadly and raises both arms, with a small celebratory bounce.'),
 'tired':(frame_tired,'A still-awake character droops, yawns, and has heavy eyelids beside a nearly empty energy indicator.'),
 'hot':(frame_hot,'A sweating character beside a high thermometer and bright sun.'),
 'cold':(frame_cold,'A shivering character crosses their arms beside a low thermometer and snowflake.'),
 'big':(frame_big,'Two balls of the same kind differ greatly in size; a moving arrow singles out the large ball.'),
 'small':(frame_small,'The same size comparison singles out the small ball with a moving arrow.'),
}
