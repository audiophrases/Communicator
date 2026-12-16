"""Individual scenes for age, wealth and everyday states. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_young(f,n):
    c=Canvas();t=f/n
    # A youthful person with a backpack and a playful upright pose.
    poly(c,[(23,14),(34,6),(48,6),(59,14),(63,33),(56,46),(46,53),(33,53),(22,46),(18,32)],'S');poly(c,[(23,14),(34,6),(48,6),(59,14),(63,25),(48,18),(37,22),(20,26)],'A');c.rect(29,30,5,5,'K');c.rect(47,30,5,5,'K');line(c,[(32,42),(40,46),(48,42)],'K',2);c.rect(18,55,17,20,'R');poly(c,[(33,53),(46,53),(59,62),(61,75),(22,75),(24,62)],'B');line(c,[(30,56),(34,72)],'Y',4);line(c,[(49,56),(46,72)],'Y',4)
    d=round(4*sin(t*4*pi));line(c,[(57,62),(65,53),(68+d,43)],'S',5);c.outline();return c


def frame_old(f,n):
    c=Canvas();t=f/n
    # An older adult has grey hair, facial lines and a walking stick.
    poly(c,[(20,17),(31,8),(48,8),(59,17),(62,36),(56,49),(46,56),(32,56),(22,49),(17,36)],'E');poly(c,[(20,17),(31,8),(48,8),(59,17),(61,27),(50,22),(40,17),(29,23),(18,28)],'N');c.rect(28,32,5,4,'K');c.rect(47,32,5,4,'K');line(c,[(30,24),(49,24)],'e',2);line(c,[(25,39),(29,41)],'e',1);line(c,[(51,41),(55,39)],'e',1);line(c,[(34,47),(40,49),(46,47)],'K',2)
    poly(c,[(32,56),(46,56),(58,63),(62,75),(13,75),(18,63)],'P');d=round(2*sin(t*2*pi));line(c,[(55,63),(64,56+d),(69,60+d)],'E',5);line(c,[(69,60+d),(69,75)],'H',4);c.outline();return c


def frame_new(f,n):
    c=Canvas();t=f/n
    # A pristine new pair of shoes is revealed inside its packaging.
    c.rect(6,42,68,31,'T');c.rect(10,45,60,24,'L');c.rect(6,42,68,5,'H');d=round(12*(1-min(1,t*1.6)));poly(c,[(6,35-d),(15,27-d),(65,27-d),(74,35-d),(74,42-d),(6,42-d)],'T')
    for x,y in ((17,49),(43,53)):
        poly(c,[(x,y),(x+10,y-4),(x+16,y+5),(x+23,y+8),(x+23,y+14),(x,y+14)],'B');c.rect(x,y+12,23,4,'W');line(c,[(x+6,y),(x+13,y+4)],'C',2)
    if t>.5:
        for x,y in ((21,17),(58,12)):line(c,[(x-5,y),(x+5,y)],'Y',2);line(c,[(x,y-5),(x,y+5)],'Y',2)
    c.outline();return c


def frame_modern(f,n):
    c=Canvas();t=f/n
    # A contemporary glass building with solar panels and a sleek electric vehicle.
    c.rect(5,69,70,6,'N');poly(c,[(10,24),(44,9),(64,18),(64,62),(10,62)],'B');poly(c,[(44,9),(64,18),(64,62),(44,62)],'b');line(c,[(21,20),(21,62)],'C',2);line(c,[(32,15),(32,62)],'C',2);line(c,[(10,35),(44,25),(64,32)],'W',2);line(c,[(10,49),(44,40),(64,46)],'W',2);c.rect(28,50,12,12,'D');poly(c,[(46,6),(66,12),(71,20),(51,14)],'D');line(c,[(52,9),(57,16)],'C',1);line(c,[(60,11),(65,18)],'C',1)
    x=49+round(5*sin(t*pi));poly(c,[(x-11,62),(x-5,54),(x+8,54),(x+13,62),(x+16,66),(x-13,66)],'W');c.rect(x-4,56,11,5,'B');c.rect(x-9,64,6,6,'D');c.rect(x+8,64,6,6,'D');c.outline();return c


def frame_rich(f,n):
    c=Canvas();t=f/n
    # An abundant collection of coins and banknotes represents material wealth.
    for i,(x,h) in enumerate(((8,26),(24,44),(40,58))):
        c.rect(x,72-h,15,h,'y');c.rect(x+2,74-h,11,h-4,'Y')
        for y in range(77-h,72,5):c.rect(x,y,15,2,'H')
        c.rect(x+1,72-h,13,4,'L')
    for x,y in ((51,29),(55,35),(58,41)):
        poly(c,[(x,y),(x+14,y-6),(x+19,y+13),(x+5,y+19)],'G');line(c,[(x+5,y+4),(x+10,y+12)],'L',3)
    d=round(2*sin(t*2*pi));line(c,[(64,9+d),(64,21+d)],'Y',2);line(c,[(58,15+d),(70,15+d)],'Y',2);c.outline();return c


def frame_poor(f,n):
    c=Canvas();t=f/n
    # A person checks an almost empty wallet; the focus is lack of money, not appearance.
    poly(c,[(12,29),(29,13),(66,19),(66,62),(28,73),(12,61)],'H');poly(c,[(12,29),(29,13),(66,19),(50,35)],'T');poly(c,[(16,29),(30,19),(59,23),(48,31)],'D');poly(c,[(12,29),(50,35),(66,19),(66,62),(50,73),(12,61)],'T');line(c,[(50,35),(50,73)],'H',2);c.rect(54,41,17,12,'H');c.rect(58,45,5,4,'Y')
    x,y=33,51+round(2*sin(t*2*pi));poly(c,[(x-7,y),(x-4,y-6),(x+4,y-6),(x+7,y),(x+4,y+6),(x-4,y+6)],'Y');c.rect(x-2,y-3,4,6,'H');c.outline();return c


def frame_ready(f,n):
    c=Canvas();t=f/n
    # A packed bag and completed preparation checklist indicate readiness.
    c.rect(6,9,35,59,'N');c.rect(9,12,29,53,'W');c.rect(16,6,16,9,'D')
    for i in range(3):
        y=23+i*14;c.rect(13,y,8,8,'N');line(c,[(14,y+3),(17,y+6),(22,y-1)],'G',2);c.rect(25,y+3,10,2,'D')
    poly(c,[(46,29),(53,20),(66,20),(73,29),(75,70),(44,70)],'B');line(c,[(54,21),(54,14),(65,14),(65,21)],'D',3);c.rect(48,35,23,31,'C');c.rect(52,47,15,15,'b');c.rect(52,47,15,3,'Y');d=round(2*sin(t*2*pi));c.rect(59,50+d,3,5,'Y');c.outline();return c


def frame_rest(f,n):
    c=Canvas();t=f/n
    # A person reclines with their feet raised during a break.
    c.rect(6,70,68,4,'N');poly(c,[(12,26),(20,24),(37,50),(66,55),(69,63),(23,63)],'T');line(c,[(25,62),(18,71)],'H',4);line(c,[(62,62),(69,71)],'H',4);d=round(sin(t*2*pi));poly(c,[(12,17+d),(21,10+d),(32,13+d),(38,23+d),(32,33+d),(20,34+d),(12,27+d)],'S');c.rect(13,17+d,19,5,'H');line(c,[(19,25+d),(23,25+d)],'K',1);line(c,[(28,25+d),(32,25+d)],'K',1);line(c,[(24,29+d),(28,30+d),(31,29+d)],'K',1)
    poly(c,[(26,34+d),(35,30+d),(49,49),(39,55),(29,47)],'G');line(c,[(43,52),(57,44),(66,53)],'B',8);line(c,[(47,55),(64,55),(72,49)],'B',7);c.rect(68,45,7,5,'D');line(c,[(32,39),(43,43),(48,39)],'S',5);c.outline();return c

LIFE_CONDITIONS={
 'young':(frame_young,'A youthful person with a backpack has a playful, lively posture.'),
 'old':(frame_old,'An older adult has grey hair, facial lines and a walking stick.'),
 'new':(frame_new,'A pristine pair of shoes is revealed inside its original packaging.'),
 'modern':(frame_modern,'Contemporary glass architecture, solar panels and a sleek electric vehicle.'),
 'rich':(frame_rich,'Abundant stacks of coins and banknotes represent material wealth.'),
 'poor':(frame_poor,'An almost empty wallet represents having little money.'),
 'ready':(frame_ready,'A completed checklist and packed bag indicate readiness.'),
 'rest':(frame_rest,'A person reclines with their feet raised during a break.'),
}
