"""Individual illustrations of life, sleep, survival and physical condition."""
from generate_pixel_direct import Canvas,draw_portrait,draw_person
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_alive(f,n):
    c=Canvas();t=f/n
    draw_person(c,24,16,shirt='G',shirt_sh='g',hair='H',skin='S',skin_sh='s',expr='happy',girl=False)
    d=round(2*sin(t*4*pi));x=57;y=25
    poly(c,[(x,y+5),(x-8-d,y-2),(x-13-d,y+3),(x-13-d,y+11),(x,y+24+d),(x+13+d,y+11),(x+13+d,y+3),(x+8+d,y-2)],'R')
    line(c,[(44,62),(49,62),(53,53),(57,70),(61,59),(66,62),(74,62)],'G',3)
    c.outline();return c


def frame_dead(f,n):
    c=Canvas();t=f/n
    # A cemetery memorial, with a wilted flower and a quiet falling leaf.
    poly(c,[(17,60),(17,26),(21,15),(31,9),(43,9),(53,15),(57,26),(57,60)],'N')
    poly(c,[(48,16),(55,23),(57,60),(49,60)],'D')
    c.rect(12,60,51,8,'n');c.rect(7,68,64,5,'T')
    c.rect(34,23,7,23,'D');c.rect(26,30,23,6,'D')
    line(c,[(63,65),(65,48),(70,51)],'g',3)
    poly(c,[(66,48),(61,42),(62,36),(67,38),(72,42),(70,48)],'m')
    x=7+round(4*sin(t*2*pi));y=11+round(41*t)
    poly(c,[(x,y),(x+5,y-2),(x+9,y+3),(x+5,y+7),(x,y+5)],'O')
    c.outline();return c


def frame_asleep(f,n):
    c=Canvas();t=f/n
    # Close-up of a sleeper, with eyes closed and blanket rising slightly.
    poly(c,[(5,40),(15,32),(39,30),(50,38),(48,57),(8,60)],'W')
    poly(c,[(13,27),(22,18),(36,17),(46,25),(48,38),(40,49),(25,50),(15,43)],'S')
    poly(c,[(13,32),(12,23),(20,15),(34,14),(44,20),(46,27),(36,24),(26,26),(19,34)],'A')
    line(c,[(24,34),(30,37),(36,34)],'K',2);line(c,[(32,42),(38,42)],'s',2)
    d=round(2*sin(t*2*pi));poly(c,[(43,38+d),(65,36+d),(73,43),(77,68),(12,68),(12,55),(36,52)],'P')
    line(c,[(24,60),(42,57+d),(62,57+d)],'p',3)
    for i in range(2):
        x=52+i*12;y=19-i*10-round(t*4);line(c,[(x,y),(x+7,y),(x,y+7),(x+7,y+7)],'C',2)
    c.outline();return c


def frame_survive(f,n):
    c=Canvas();t=f/n
    # A stranded swimmer stays afloat inside a rescue ring as waves move.
    poly(c,[(4,45),(14,40),(24,45),(34,40),(44,45),(54,40),(64,45),(75,40),(75,74),(4,74)],'B')
    poly(c,[(29,28),(32,20),(42,17),(51,23),(53,35),(47,43),(34,43),(27,35)],'E')
    c.rect(31,20,19,5,'h');c.rect(34,29,4,3,'K');c.rect(44,29,4,3,'K');line(c,[(35,36),(41,39),(47,36)],'K',2)
    d=round(2*sin(t*2*pi))
    outer=[(40+round(30*cos(i*pi/12)),48+d+round(14*sin(i*pi/12))) for i in range(24)]
    inner=[(40+round(17*cos(i*pi/12)),48+d+round(6*sin(i*pi/12))) for i in range(24)]
    poly(c,outer,'O');poly(c,inner,'B')
    for x in (15,58):c.rect(x,43+d,7,10,'W')
    line(c,[(7,65+d),(17,61+d),(27,65+d),(37,61+d),(47,65+d),(57,61+d),(69,65+d)],'C',3)
    c.outline();return c


def frame_fitness(f,n):
    c=Canvas();t=f/n
    # A person actively lifts dumbbells with alternating arm positions.
    draw_person(c,40,9,shirt='B',shirt_sh='b',hair='h',skin='E',skin_sh='e',expr='happy',girl=False)
    d=round(10*sin(t*2*pi));a=31+d;b=31-d
    line(c,[(25,41),(17,45),(12,a)],'E',5);line(c,[(55,41),(63,45),(68,b)],'E',5)
    for x,y in ((12,a),(68,b)):
        c.rect(x-9,y-2,18,4,'D');c.rect(x-10,y-7,5,14,'N');c.rect(x+5,y-7,5,14,'N')
    c.rect(17,70,46,3,'g');c.outline();return c


def frame_fat(f,n):
    c=Canvas();t=f/n
    # Neutral body-size illustration, without judgment or an evaluative symbol.
    poly(c,[(28,10),(34,5),(46,5),(52,10),(55,21),(50,29),(30,29),(25,21)],'E')
    c.rect(28,7,24,7,'h');c.rect(33,18,4,3,'K');c.rect(44,18,4,3,'K');line(c,[(34,24),(40,26),(46,24)],'e',2)
    d=round(sin(t*2*pi))
    poly(c,[(30,29),(19,32),(10,45),(12,61),(19,63),(20,48),(17-d,65),(25,69),(55,69),(63+d,65),(60,48),(61,63),(68,61),(70,45),(61,32),(50,29)],'P')
    poly(c,[(27,69),(39,69),(37,76),(24,76)],'D');poly(c,[(42,69),(53,69),(56,76),(43,76)],'D')
    line(c,[(25,59+d),(40,63+d),(55,59+d)],'p',3)
    c.outline();return c


def frame_height(f,n):
    c=Canvas();t=f/n
    draw_person(c,27,17,shirt='C',shirt_sh='c',hair='A',skin='S',skin_sh='s',expr='neutral',girl=True)
    c.rect(54,5,12,69,'Y');c.rect(62,5,4,69,'y')
    for y in range(9,74,7):c.rect(54,y,7 if y%2 else 4,2,'K')
    d=round(2*sin(t*2*pi));c.rect(10,16+d,44,3,'O');c.rect(8,16+d,3,51-d,'O');c.rect(8,67,13,3,'O')
    c.outline();return c


def frame_weight(f,n):
    c=Canvas();t=f/n
    # Bathroom scale with a moving pointer and two feet on its platform.
    poly(c,[(13,18),(67,18),(74,25),(74,65),(67,72),(13,72),(6,65),(6,25)],'C')
    c.rect(22,23,36,19,'W')
    for x in (26,33,40,47,54):c.rect(x,26,2,4,'D')
    d=round(6*sin(t*2*pi));line(c,[(40,38),(40+d,28)],'R',2)
    for x in (23,48):
        poly(c,[(x,44),(x+7,42),(x+12,47),(x+12,62),(x+8,68),(x,68),(x-4,62),(x-4,49)],'S')
        c.rect(x-2,45,5,4,'L')
    c.outline();return c

HEALTH_LIFE={
 'alive':(frame_alive,'A living person beside a beating heart and pulse trace.'),
 'dead':(frame_dead,'A cemetery memorial with a wilted flower, representing death respectfully.'),
 'asleep':(frame_asleep,'A sleeping face with closed eyes and the subtle rise of a blanket.'),
 'survive':(frame_survive,'A swimmer remains alive and afloat in a rescue ring.'),
 'fitness':(frame_fitness,'A person exercises with alternating dumbbell lifts.'),
 'fat':(frame_fat,'A respectful, neutral illustration of a larger-bodied person.'),
 'height':(frame_height,'A person stands beside a vertical measuring scale.'),
 'weight':(frame_weight,'Feet rest on a weighing scale while the pointer settles.'),
}
