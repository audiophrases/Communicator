"""Custom semantic animations for health vocabulary. Visual review deferred."""
from generate_pixel_direct import Canvas,draw_portrait,draw_person
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_virus(f,n):
    c=Canvas();t=f/n
    # Viral particle with capsid, radial surface proteins and internal genetic material.
    for i in range(10):
        a=i*pi/5+t*pi/5
        x,y=40+round(24*cos(a)),40+round(24*sin(a))
        xx,yy=40+round(33*cos(a)),40+round(33*sin(a))
        line(c,[(x,y),(xx,yy)],'p',4);c.rect(xx-3,yy-3,7,7,'P')
    poly(c,[(40+round(24*cos(i*pi/8)),40+round(24*sin(i*pi/8))) for i in range(16)],'G')
    poly(c,[(40+round(17*cos(i*pi/8)),40+round(17*sin(i*pi/8))) for i in range(16)],'g')
    line(c,[(25,35),(32,28),(42,33),(36,40),(47,47),(54,40),(49,53)],'Y',4)
    c.outline();return c


def frame_flu(f,n):
    c=Canvas();t=f/n
    draw_portrait(c,29,8,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    # Flushed cheeks, closed eyes, thermometer and shivering marks.
    c.rect(16,30,7,5,'M');c.rect(36,30,7,5,'M')
    line(c,[(24,39),(31,39),(34,42)],'K',2)
    poly(c,[(34,40),(56,48),(54,53),(32,44)],'W')
    line(c,[(36,43),(48,47)],'R',2)
    c.rect(52,47,5,5,'N')
    d=round(2*sin(t*4*pi));line(c,[(5,20+d),(8,25+d),(4,30+d)],'C',2)
    line(c,[(56,16-d),(60,21-d),(56,26-d)],'C',2)
    c.rect(65,13,6,26,'W');c.rect(67,21,2,16,'R');c.rect(63,35,10,10,'R')
    c.outline();return c


def frame_injured(f,n):
    c=Canvas();t=f/n
    # Bent arm protected in a triangular medical sling.
    draw_person(c,39,5,shirt='G',shirt_sh='g',hair='h',skin='E',skin_sh='e',expr='neutral',girl=False)
    poly(c,[(21,28),(47,34),(56,47),(45,56),(23,52)],'W')
    line(c,[(22,29),(39,16),(55,45)],'N',3)
    poly(c,[(20,41),(32,43),(45,45),(48,50),(41,54),(26,51)],'E')
    c.rect(27,42,11,11,'L');c.rect(29,45,7,5,'N')
    d=round(2*sin(t*2*pi));line(c,[(9,39+d),(14,43+d),(10,48+d)],'R',2)
    c.outline();return c


def frame_injure(f,n):
    c=Canvas();t=f/n
    # Hammer accidentally strikes the thumb holding a small nail.
    c.rect(5,62,70,10,'T');c.rect(5,69,70,3,'t')
    poly(c,[(5,44),(15,39),(24,40),(34,47),(45,44),(50,49),(46,58),(33,59),(25,62),(6,60)],'S')
    c.rect(40,43,5,19,'D');c.rect(37,42,11,3,'N')
    y=12+round(25*max(0,sin(t*2*pi)))
    poly(c,[(53,y+8),(59,y+4),(74,y+27),(68,y+31)],'T')
    c.rect(30,y,30,12,'D');c.rect(31,y,29,4,'N')
    if y>=31:
        poly(c,[(28,40),(30,33),(36,38),(40,32),(43,40),(50,41),(44,46),(47,52),(38,49),(32,54),(32,47),(25,45)],'Y')
    c.outline();return c


def frame_painful(f,n):
    c=Canvas();t=f/n
    draw_portrait(c,40,9,shirt='P',shirt_sh='p',hair='A',expr='neutral')
    # Squeezed eyes and grimace; pain radiates from one cheek.
    line(c,[(22,28),(30,31),(23,34)],'K',3)
    line(c,[(56,28),(48,31),(55,34)],'K',3)
    c.rect(31,40,18,8,'K');c.rect(33,41,14,4,'W')
    c.rect(53,38,7,7,'R')
    d=round(3*sin(t*4*pi))
    poly(c,[(63,32+d),(71,26+d),(68,36+d),(76,37+d),(65,49+d),(68,40+d),(61,39+d)],'Y')
    c.outline();return c


def frame_patient(f,n):
    c=Canvas();t=f/n
    # Person lying in a clinical bed beside a vital-sign monitor.
    c.rect(5,47,68,17,'N');c.rect(5,62,68,6,'D');c.rect(8,68,5,8,'D');c.rect(64,68,5,8,'D')
    c.rect(8,39,24,13,'W')
    poly(c,[(13,33),(25,30),(33,37),(34,45),(28,50),(15,49),(10,41)],'S')
    c.rect(13,32,14,5,'H');c.rect(22,39,4,3,'K')
    d=round(sin(t*2*pi));poly(c,[(34,45),(42,41+d),(66,44),(69,60),(34,60)],'B')
    c.rect(55,5,22,25,'D');c.rect(58,8,16,19,'K')
    x=59+round(t*12);line(c,[(59,18),(62,18),(64,13),(66,22),(68,18),(73,18)],'G',2);c.rect(x,16,2,2,'W')
    line(c,[(65,30),(65,35),(39,35),(29,44)],'N',2)
    c.outline();return c


def frame_treatment(f,n):
    c=Canvas();t=f/n
    # Medical care: a bandage wraps an injured forearm in successive turns.
    poly(c,[(6,29),(23,25),(59,34),(72,40),(72,51),(58,57),(21,50),(6,45)],'E')
    c.rect(37,39,9,5,'R')
    turns=min(6,int(t*8))
    for i in range(turns):
        x=24+i*6;poly(c,[(x,30),(x+8,32),(x+4,54),(x-4,52)],'W');line(c,[(x+5,33),(x+1,51)],'N',2)
    x=24+turns*6;y=12+round(2*sin(t*2*pi));c.rect(x-4,y,12,16,'W');c.rect(x,y+3,4,10,'N')
    line(c,[(x+2,y+16),(x-2,32)],'W',5)
    c.outline();return c

NOUNS_HEALTH={
 'virus':(frame_virus,'A rotating viral particle with surface proteins and internal genetic material.'),
 'flu':(frame_flu,'A feverish person with flushed cheeks, thermometer and chills.'),
 'injured':(frame_injured,'A person wearing a medical sling and a bandage on an injured arm.'),
 'injure':(frame_injure,'An accidental hammer strike causes injury to a thumb.'),
 'painful':(frame_painful,'A grimacing face with pain marks radiating from a sore cheek.'),
 'patient':(frame_patient,'A person resting in a hospital bed connected to a vital-sign monitor.'),
 'treatment':(frame_treatment,'A medical bandage is progressively wrapped around an injured forearm.'),
}
