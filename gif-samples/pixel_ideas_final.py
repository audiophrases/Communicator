"""Final eight individually authored vocabulary concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_addition(f,n):
    c=Canvas();t=f/n
    # Two red counters and one blue counter combine into a total of three.
    c.rect(6,7,68,66,'W');c.rect(6,7,68,5,'B');digit(c,12,17,2,'D',2);digit(c,37,17,1,'D',2);digit(c,59,17,3,'G',2);line(c,[(23,22),(31,22)],'D',2);line(c,[(27,18),(27,26)],'D',2);line(c,[(47,20),(55,20)],'D',2);line(c,[(47,25),(55,25)],'D',2)
    u=min(1,t*1.35);c.rect(13,57,54,10,'N');c.rect(13,57,54,3,'D')
    for i,(sx,sy,ex,col) in enumerate(((15,38,25,'R'),(29,38,40,'R'),(53,38,55,'B'))):
        x=round(sx+(ex-sx)*u);y=round(sy+(50-sy)*u);poly(c,[(x+round(5*cos(a*pi/12)),y+round(5*sin(a*pi/12))) for a in range(24)],col)
    c.outline();return c


def frame_factor(f,n):
    c=Canvas();t=f/n
    # Sunlight and water are two contributing factors in plant growth.
    c.rect(6,7,68,66,'L');poly(c,[(18+round(8*cos(a*pi/12)),19+round(8*sin(a*pi/12))) for a in range(24)],'Y');
    for i in range(8):
        a=i*pi/4;line(c,[(18+round(10*cos(a)),19+round(10*sin(a))),(18+round(13*cos(a)),19+round(13*sin(a)))],'O',2)
    poly(c,[(61,8),(70,21),(69,27),(65,31),(57,31),(53,27),(52,21)],'B');c.rect(56,22,3,5,'C');c.rect(25,60,30,7,'T');poly(c,[(29,67),(51,67),(48,73),(32,73)],'H');h=15+round(10*min(1,t*1.35));line(c,[(40,60),(40,60-h)],'g',3);poly(c,[(40,49),(29,40),(27,45),(34,52),(40,54)],'G');poly(c,[(40,44),(51,36),(54,42),(40,49)],'G');line(c,[(23,31),(32,42)],'O',2);poly(c,[(27,42),(34,45),(33,37)],'O');line(c,[(57,34),(48,43)],'B',2);poly(c,[(47,37),(46,46),(54,44)],'B');c.outline();return c


def frame_matter(f,n):
    c=Canvas();t=f/n
    # Two people discuss a specific matter represented by a broken household object.
    c.rect(7,53,66,8,'T');c.rect(11,61,5,12,'H');c.rect(64,61,5,12,'H')
    for x,skin,hair,col in ((16,'S','H','P'),(64,'E','h','B')):
        c.rect(x-8,28,17,19,skin);c.rect(x-8,28,17,5,hair);c.rect(x-11,47,23,6,col);c.rect(x-4,38,3,3,'D');c.rect(x+3,38,3,3,'D')
    c.rect(29,7,22,21,'W');poly(c,[(35,28),(45,28),(40,33)],'W');poly(c,[(33,12),(46,12),(44,24),(35,24)],'B');line(c,[(39,12),(37,17),(42,20),(40,24)],'W',1);c.rect(33,43,14,10,'B');line(c,[(39,43),(37,47),(42,49),(40,53)],'W',1);d=round(3*sin(t*4*pi));line(c,[(26,49),(30,40),(34,40+d)],'S',3);line(c,[(54,49),(49,43),(46,43-d)],'E',3);c.outline();return c


def frame_symbol(f,n):
    c=Canvas();t=f/n
    # A conventional heart symbol represents affection between people.
    c.rect(7,7,66,66,'L');d=round(3*sin(t*2*pi));poly(c,[(40,36+d),(20,19+d),(20,11+d),(27,7+d),(34,9+d),(40,15+d),(46,9+d),(53,7+d),(60,11+d),(60,19+d)],'M')
    for x,skin,hair,col in ((24,'E','h','G'),(56,'S','H','B')):
        c.rect(x-8,42,17,17,skin);c.rect(x-8,42,17,5,hair);c.rect(x-11,59,23,14,col);c.rect(x-4,50,3,3,'D');c.rect(x+3,50,3,3,'D');line(c,[(x-4,55),(x,57),(x+4,55)],'H',1)
    line(c,[(34,65),(40,61),(46,65)],'S',4);c.outline();return c


def frame_term(f,n):
    c=Canvas();t=f/n
    # A school term is a continuous period spanning several calendar months.
    for i,x in enumerate((6,30,54)):
        c.rect(x,10,20,39,'W');c.rect(x,10,20,8,'B');v=9+i
        if v<10:digit(c,x+8,12,v,'W',1)
        else:digit(c,x+5,12,1,'W',1);digit(c,x+10,12,v-10,'W',1)
        for a in range(3):
            for b in range(4):c.rect(x+3+a*5,22+b*5,3,3,'G')
    u=min(1,t*1.35);x=8+round(62*u);line(c,[(8,54),(8,58),(72,58),(72,54)],'D',2);c.rect(8,56,max(1,x-8),4,'O');c.rect(31,63,18,10,'B');c.rect(34,65,12,6,'W');c.outline();return c


def frame_theme(f,n):
    c=Canvas();t=f/n
    # A central environmental theme connects several related ideas.
    c.rect(6,7,68,66,'L');poly(c,[(40+round(12*cos(a*pi/24)),37+round(12*sin(a*pi/24))) for a in range(48)],'B');poly(c,[(31,29),(40,27),(45,32),(42,40),(35,41),(32,47)],'G');poly(c,[(48,37),(51,43),(45,47),(42,43)],'G');c.rect(9,9,18,17,'W');c.rect(53,9,18,17,'W');c.rect(9,53,18,17,'W');c.rect(53,53,18,17,'W');poly(c,[(18,11),(25,21),(11,21)],'G');c.rect(17,21,3,4,'H');poly(c,[(62,11),(67,19),(64,24),(58,24),(56,19)],'B');c.rect(13,58,10,9,'N');line(c,[(11,57),(25,57)],'D',2);c.rect(56,57,12,8,'Y');c.rect(61,65,3,3,'H');pts=[[(25,24),(31,30)],[(55,24),(49,30)],[(25,55),(31,45)],[(55,55),(49,45)]];k=min(3,int(t*4));
    for i,p in enumerate(pts):line(c,p,'O' if i==k else 'N',2)
    c.outline();return c


def frame_theory(f,n):
    c=Canvas();t=f/n
    # A model explains observations and is compared with an experiment.
    c.rect(7,7,30,43,'W');c.rect(7,7,30,6,'B');c.rect(12,18,7,7,'Y');c.rect(24,18,7,7,'B');line(c,[(15,29),(28,29)],'D',1);line(c,[(12,36),(31,36)],'N',2);line(c,[(12,42),(26,42)],'N',2);c.rect(43,7,30,43,'L');c.rect(46,37,24,7,'T');c.rect(55,14,6,7,'Y');u=min(1,t*1.35);y=23+round(7*u);c.rect(55,y,6,6,'B');line(c,[(37,28),(43,28)],'O',2);c.rect(13,57,54,16,'W');c.rect(18,62,29,2,'N');c.rect(18,67,22,2,'N');
    if u>.8:line(c,[(52,64),(56,68),(63,60)],'G',2)
    c.outline();return c


def frame_trend(f,n):
    c=Canvas();t=f/n
    # A sequence of fluctuating measurements follows a longer-term upward trend.
    c.rect(7,7,66,66,'W');line(c,[(13,13),(13,65),(69,65)],'D',2)
    for y in (22,35,48,61):line(c,[(15,y),(68,y)],'N',1)
    pts=[(16,56),(24,49),(32,53),(40,38),(48,43),(57,26),(66,20)];u=min(1,t*1.35);k=min(5,int(u*6));q=min(1,u*6-k);a,b=pts[k],pts[k+1];x=round(a[0]+(b[0]-a[0])*q);y=round(a[1]+(b[1]-a[1])*q);line(c,pts[:k+1]+[(x,y)],'B',3);line(c,[(18,61),(64,15)],'G',2);poly(c,[(55,15),(67,12),(64,24)],'G');c.outline();return c

IDEAS_FINAL={
 'addition':(frame_addition,'Two red counters and one blue counter illustrate mathematical addition.'),
 'factor':(frame_factor,'Sunlight and water contribute to plant growth.'),
 'matter':(frame_matter,'Two people discuss a particular household matter.'),
 'symbol':(frame_symbol,'A conventional heart symbol represents affection.'),
 'term':(frame_term,'A school term spans a continuous period of calendar months.'),
 'theme':(frame_theme,'A central environmental theme connects several related topics.'),
 'theory':(frame_theory,'An explanatory model is compared with an experimental observation.'),
 'trend':(frame_trend,'Fluctuating measurements exhibit a longer-term upward direction.'),
}
