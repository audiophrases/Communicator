"""Individual semantic scenes for evaluation and unexpected outcomes."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_lucky(f,n):
    c=Canvas();t=f/n
    # A falling coin lands on the winning square of a simple prize board.
    c.rect(6,38,68,34,'B');c.rect(10,42,60,26,'W')
    for i in range(3):c.rect(12+i*19,46,16,18,'N')
    c.rect(50,46,16,18,'G')
    line(c,[(53,54),(57,59),(64,50)],'W',3)
    x=17+round(40*min(1,t*1.6));y=8+round(33*min(1,t*1.6))
    poly(c,[(x-7,y),(x-4,y-6),(x+4,y-6),(x+7,y),(x+4,y+6),(x-4,y+6)],'Y');c.rect(x-1,y-3,3,7,'O')
    if t>.7:
        line(c,[(67,15),(67,27)],'Y',2);line(c,[(61,21),(73,21)],'Y',2)
    c.outline();return c


def frame_impressive(f,n):
    c=Canvas();t=f/n
    # A monumental sandcastle towers above the person who built it.
    c.rect(5,70,70,5,'T')
    for x,y,w,h in ((7,26,17,44),(28,15,24,55),(56,26,17,44)):
        c.rect(x,y,w,h,'Y');c.rect(x+w-4,y,4,h,'y')
        for k in range(3):c.rect(x+k*(w//3),y-6,4,8,'Y')
        c.rect(x+w//2-3,y+10,6,9,'H')
    poly(c,[(32,70),(32,52),(36,46),(44,46),(48,52),(48,70)],'H')
    c.rect(39,5,3,10,'D');d=round(2*sin(t*2*pi));poly(c,[(42,5),(54,7+d),(42,12)],'R')
    c.rect(62,52,7,7,'S');c.rect(61,59,9,7,'B');line(c,[(63,66),(62,73)],'D',2);line(c,[(68,66),(69,73)],'D',2)
    c.outline();return c


def frame_incredible(f,n):
    c=Canvas();t=f/n
    # A magician reveals a rabbit emerging from an apparently empty hat.
    c.rect(13,50,54,7,'D');c.rect(22,51,36,23,'K');c.rect(22,56,36,6,'P')
    d=round(21*min(1,max(0,(t-.15)*2.5)));y=49-d
    if d>0:
        c.rect(27,y-20,9,22,'W');c.rect(43,y-20,9,22,'W');c.rect(30,y-17,3,15,'M');c.rect(46,y-17,3,15,'M')
        poly(c,[(25,y),(32,y-5),(47,y-5),(54,y),(54,y+10),(47,y+16),(32,y+16),(25,y+10)],'W')
        c.rect(32,y+4,4,4,'K');c.rect(44,y+4,4,4,'K');c.rect(38,y+10,4,3,'M')
    c.rect(13,50,54,7,'D')
    if t>.35:line(c,[(12,13),(12,25)],'Y',2);line(c,[(6,19),(18,19)],'Y',2)
    c.outline();return c


def frame_incredibly(f,n):
    c=Canvas();t=f/n
    # A remarkably high stack of balanced cups defies ordinary expectations.
    c.rect(4,70,72,5,'T')
    for i in range(6):
        y=61-i*10;x=28+round(3*sin(t*2*pi+i));w=24-i*2
        poly(c,[(x,y),(x+w,y),(x+w-3,y+9),(x+3,y+9)],('B','G','R','P','O','C')[i])
    for x in (11,65):
        d=round(2*sin(t*2*pi));line(c,[(x,13-d),(x,24+d)],'Y',2);line(c,[(x-5-d,18),(x+5+d,18)],'Y',2)
    c.outline();return c


def frame_horrible(f,n):
    c=Canvas();t=f/n
    # A ruined birthday cake has collapsed, with icing and candles scattered.
    poly(c,[(6,58),(14,51),(65,51),(74,59),(65,69),(15,69)],'W')
    poly(c,[(17,41),(27,35),(39,45),(55,39),(62,57),(52,61),(19,60)],'T')
    poly(c,[(17,41),(27,35),(39,45),(55,39),(59,48),(48,50),(39,48),(27,44),(20,47)],'M')
    line(c,[(29,37),(24,24)],'B',4);line(c,[(54,41),(65,32)],'R',4);c.rect(8,63,7,4,'M')
    d=round(3*sin(t*2*pi));line(c,[(37,13+d),(43,23+d)],'R',4);line(c,[(43,13+d),(37,23+d)],'R',4)
    c.outline();return c


def frame_lovely(f,n):
    c=Canvas();t=f/n
    # A mother bird tenderly shelters her chick in a nest.
    poly(c,[(9,55),(24,49),(56,49),(71,55),(64,69),(16,69)],'T')
    for y in (58,63):line(c,[(13,y),(29,y+2),(49,y),(67,y+1)],'H',2)
    poly(c,[(13,32),(25,23),(42,26),(48,40),(43,54),(20,54),(10,44)],'B')
    poly(c,[(15,37),(4,33),(10,45)],'b');c.rect(31,30,4,4,'K');poly(c,[(44,32),(54,36),(44,40)],'O')
    d=round(2*sin(t*2*pi));poly(c,[(47,43+d),(55,38+d),(63,43+d),(66,53),(49,55)],'Y');c.rect(57,44+d,3,3,'K');c.rect(65,48+d,6,3,'O')
    poly(c,[(56,8),(62,5),(68,9),(68,15),(56,25),(44,15),(44,9),(50,5)],'M')
    c.outline();return c


def frame_ugly(f,n):
    c=Canvas();t=f/n
    # An unattractive, damaged vase rather than a judgement about a person's looks.
    poly(c,[(24,10),(56,10),(53,22),(49,30),(64,47),(63,64),(55,73),(25,73),(15,63),(18,44),(31,30),(27,22)],'g')
    c.rect(24,10,32,5,'T');poly(c,[(20,45),(33,38),(46,51),(56,40),(61,48),(45,60),(30,49),(20,57)],'O')
    line(c,[(44,12),(37,25),(43,35),(35,46),(40,62)],'K',2)
    d=round(2*sin(t*2*pi));c.rect(58,66+d,5,4,'T');c.rect(66,69-d,4,3,'g')
    c.outline();return c

EVALUATION={
 'lucky':(frame_lucky,'A moving coin happens to land on the winning prize square.'),
 'impressive':(frame_impressive,'An elaborate monumental sandcastle dwarfs its builder.'),
 'incredible':(frame_incredible,'A rabbit appears unexpectedly from a magician\'s hat.'),
 'incredibly':(frame_incredibly,'An exceptionally tall stack of cups remains balanced.'),
 'horrible':(frame_horrible,'A collapsed birthday cake lies ruined with scattered candles.'),
 'lovely':(frame_lovely,'A mother bird tenderly shelters her chick in a nest.'),
 'ugly':(frame_ugly,'A cracked, misshapen vase has damaged decoration; no judgement of human appearance.'),
}
