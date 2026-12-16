"""Individual semantic scenes for judgement, suitability and necessity. Visual review pending."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_necessary(f,n):
    c=Canvas();t=f/n
    # A wilting plant needs water; droplets restore its upright leaves.
    poly(c,[(20,53),(51,53),(46,73),(25,73)],'O');c.rect(18,50,35,6,'o')
    d=round(13*min(1,t*1.6));line(c,[(35,50),(35,37),(31,29-d)],'g',4)
    poly(c,[(34,41),(17,40-d),(14,30-d),(27,33-d)],'G');poly(c,[(35,35),(47,26-d),(57,30-d),(49,39-d)],'G')
    c.rect(57,9,16,19,'B');line(c,[(57,17),(48,25),(45,32)],'B',5);line(c,[(73,12),(77,17),(73,24)],'b',3)
    for i in range(3):
        y=33+int((t*20+i*7)%17);c.rect(43-i*3,y,3,5,'C')
    c.outline();return c


def frame_unnecessary(f,n):
    c=Canvas();t=f/n
    # An additional wheel is redundant beside a complete four-wheeled vehicle.
    poly(c,[(7,39),(19,25),(47,25),(59,39),(65,39),(65,55),(7,55)],'B')
    c.rect(22,28,21,10,'C');c.rect(14,49,12,13,'K');c.rect(46,49,12,13,'K');c.rect(17,52,6,6,'N');c.rect(49,52,6,6,'N')
    d=round(2*sin(t*2*pi));poly(c,[(59,10+d),(69,10+d),(75,17+d),(75,27+d),(69,34+d),(59,34+d),(53,27+d),(53,17+d)],'D');c.rect(60,17+d,9,10,'N')
    line(c,[(52,7),(76,37)],'R',4);line(c,[(76,7),(52,37)],'R',4)
    c.outline();return c


def frame_suitable(f,n):
    c=Canvas();t=f/n
    # A raincoat and boots match rainy weather.
    poly(c,[(8,14),(17,7),(29,7),(37,14),(45,7),(57,7),(65,14),(72,37),(59,44),(53,31),(53,56),(20,56),(20,31),(14,44),(3,37)],'Y')
    line(c,[(37,14),(37,55)],'o',3);c.rect(26,35,7,9,'y');c.rect(42,35,7,9,'y')
    for x in (24,43):poly(c,[(x,59),(x+10,59),(x+10,69),(x+16,69),(x+16,75),(x,75)],'B')
    for i in range(3):
        y=9+int((t*18+i*11)%32);line(c,[(75,y),(72,y+6)],'C',2)
    c.outline();return c


def frame_unable(f,n):
    c=Canvas();t=f/n
    # A person stretches upward but cannot reach a high object.
    c.rect(39,9,36,6,'T');c.rect(54,2,12,7,'R');c.rect(69,15,6,60,'t')
    poly(c,[(20,27),(34,27),(40,34),(40,44),(34,50),(20,50),(14,44),(14,34)],'S');c.rect(16,28,23,6,'H');c.rect(31,38,4,3,'K')
    c.rect(18,50,18,14,'G');line(c,[(22,64),(21,74)],'D',5);line(c,[(32,64),(34,74)],'D',5)
    d=round(4*sin(t*2*pi));line(c,[(35,52),(43,37),(44,24-d)],'S',5)
    line(c,[(49,19),(59,29)],'R',3);line(c,[(59,19),(49,29)],'R',3)
    c.outline();return c


def frame_unfair(f,n):
    c=Canvas();t=f/n
    # Two equal-sized plates receive visibly unequal portions.
    for x,col in ((19,'B'),(61,'P')):
        c.rect(x-7,8,15,15,'S');c.rect(x-7,8,15,5,'H');c.rect(x-10,23,21,14,col);c.rect(x-4,17,3,3,'K');c.rect(x+3,17,3,3,'K')
        poly(c,[(x-16,59),(x+16,59),(x+12,69),(x-12,69)],'W')
    for x,y in ((11,49),(21,49),(16,40),(27,40),(60,50)):
        d=round(2*sin(t*2*pi)) if x<35 else 0
        c.rect(x-4,y+d,9,9,'R');c.rect(x,y-2+d,2,3,'G')
    line(c,[(55,30),(61,27),(67,30)],'K',2)
    c.outline();return c


def frame_sensible(f,n):
    c=Canvas();t=f/n
    # A person checks an approaching rain cloud and chooses an umbrella.
    poly(c,[(8,15),(15,8),(26,8),(34,15),(31,23),(9,23)],'N')
    for i in range(3):
        y=25+int((t*13+i*5)%14);line(c,[(11+i*9,y),(8+i*9,y+6)],'C',2)
    draw_portrait(c,29,25,shirt='G',shirt_sh='g',hair='H',expr='neutral')
    poly(c,[(45,43),(48,33),(56,25),(65,25),(73,33),(77,43),(65,40),(56,43)],'R');line(c,[(61,29),(61,66),(54,66),(54,61)],'D',3)
    if t>.35:line(c,[(48,10),(55,17),(69,4)],'G',3)
    c.outline();return c


def frame_responsible(f,n):
    c=Canvas();t=f/n
    # A pet owner fulfills daily care tasks by filling water and food bowls.
    poly(c,[(9,39),(9,27),(15,19),(25,19),(31,27),(32,39),(42,49),(42,65),(14,65),(8,53)],'T')
    poly(c,[(9,29),(5,20),(11,12),(18,20)],'H');poly(c,[(25,20),(34,12),(38,21),(31,31)],'H');c.rect(24,30,4,4,'K');c.rect(29,39,5,4,'K')
    poly(c,[(45,58),(75,58),(70,70),(50,70)],'B');c.rect(50,56,20,5,'C')
    c.rect(48,9,19,25,'C');c.rect(52,5,11,5,'N');line(c,[(48,25),(42,34),(42,44)],'B',4)
    for i in range(3):
        y=44+int((t*17+i*5)%13);c.rect(41+i*3,y,3,4,'C')
    c.outline();return c


def frame_proper(f,n):
    c=Canvas();t=f/n
    # Correctly fitted bicycle helmet and secured chin strap.
    draw_portrait(c,40,17,shirt='B',shirt_sh='b',hair='h',expr='neutral')
    poly(c,[(13,33),(13,22),(22,12),(37,7),(52,9),(63,17),(67,31),(54,29),(27,29)],'Y')
    c.rect(25,15,5,9,'y');c.rect(37,12,5,11,'y');c.rect(49,15,5,9,'y')
    line(c,[(22,31),(31,48),(40,53),(49,48),(58,31)],'D',3);c.rect(38,49,7,6,'N')
    d=round(2*sin(t*2*pi));line(c,[(58,59+d),(64,65+d),(74,53+d)],'G',3)
    c.outline();return c

JUDGEMENT={
 'necessary':(frame_necessary,'A wilting plant requires water to recover.'),
 'unnecessary':(frame_unnecessary,'An extra wheel is unnecessary beside an already complete car.'),
 'suitable':(frame_suitable,'A raincoat and boots are appropriate for rainy conditions.'),
 'unable':(frame_unable,'A person stretches but cannot reach an object on a high shelf.'),
 'unfair':(frame_unfair,'Two people receive clearly unequal portions despite equal plates.'),
 'sensible':(frame_sensible,'A person notices rain and sensibly chooses an umbrella.'),
 'responsible':(frame_responsible,'A pet owner takes responsibility for providing fresh water.'),
 'proper':(frame_proper,'A bicycle helmet is correctly fitted and its chin strap fastened.'),
}
