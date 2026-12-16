"""Individually authored research and scientific inquiry scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_research(f,n):
    c=Canvas();t=f/n
    # Several sources are investigated and their findings collected in one research notebook.
    c.rect(5,8,29,39,'B');c.rect(8,11,23,33,'W');c.rect(12,16,15,4,'B')
    for y in (24,30,36):c.rect(12,y,17,2,'N')
    c.rect(43,7,32,28,'D');c.rect(46,10,26,22,'C');c.rect(49,14,20,3,'B');c.rect(49,21,17,2,'D');c.rect(49,26,14,2,'N')
    c.rect(23,49,39,26,'G');c.rect(27,52,31,20,'W')
    for i in range(3):
        if t>.15+i*.2:c.rect(31,56+i*5,23-i*4,2,'D')
    x=20+round(36*(1-cos(t*2*pi))/2);y=25-round(8*sin(t*2*pi));r=11
    line(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(25)],'O',3);line(c,[(x+8,y+8),(x+15,y+15)],'T',4)
    c.outline();return c


def frame_researcher(f,n):
    c=Canvas();t=f/n
    # A researcher systematically examines a specimen and records observations.
    poly(c,[(12,8),(33,8),(41,16),(41,31),(33,39),(12,39),(4,31),(4,16)],'E');c.rect(8,8,29,7,'h');c.rect(13,23,4,4,'K');c.rect(27,23,4,4,'K');c.rect(6,39,34,32,'W')
    c.rect(43,54,31,6,'D');line(c,[(67,53),(67,38),(58,29)],'N',6);poly(c,[(48,10),(56,7),(68,23),(59,30)],'B');line(c,[(59,29),(53,38)],'D',5);c.rect(43,39,22,4,'N');c.rect(49,36,9,3,'G')
    c.rect(5,70,70,6,'T');poly(c,[(23,55),(45,55),(49,70),(20,70)],'W');c.rect(27,60,14,2,'N')
    d=round(4*sin(t*2*pi));line(c,[(31,44),(33,53),(34+d,62)],'E',5);line(c,[(34+d,62),(40+d,50)],'Y',2)
    c.outline();return c


def frame_experiment(f,n):
    c=Canvas();t=f/n
    # Two seedlings receive different amounts of light in a controlled experiment.
    for x in (8,46):
        c.rect(x,10,26,62,'N');c.rect(x+2,12,22,58,'W');poly(c,[(x+5,57),(x+21,57),(x+18,69),(x+8,69)],'T');c.rect(x+4,55,18,4,'H')
    c.rect(13,17,16,9,'Y');line(c,[(16,30),(14,37)],'Y',2);line(c,[(21,30),(21,38)],'Y',2);line(c,[(27,30),(29,37)],'Y',2)
    c.rect(48,12,22,18,'D');c.rect(52,17,8,8,'N')
    h=8+round(15*min(1,t*1.7));line(c,[(21,56),(21,56-h)],'G',3);poly(c,[(21,57-h),(12,50-h),(13,56-h)],'G');poly(c,[(21,52-h),(30,45-h),(29,53-h)],'G')
    line(c,[(59,56),(59,47-round(3*t))],'g',3);poly(c,[(59,49),(53,44),(53,50)],'g')
    c.outline();return c


def frame_lab(f,n):
    c=Canvas();t=f/n
    # A laboratory contains benches, scientific apparatus and glassware.
    c.rect(5,7,70,66,'L');c.rect(8,10,64,28,'W');c.rect(11,13,22,20,'B');c.rect(15,17,14,12,'C');c.rect(44,13,24,20,'N')
    for x in (48,56,64):c.rect(x,18,4,12,'C');c.rect(x,25,4,5,'G')
    c.rect(5,58,70,6,'T');c.rect(10,64,5,10,'H');c.rect(65,64,5,10,'H')
    poly(c,[(13,37),(23,37),(23,45),(31,54),(27,58),(9,58),(5,54),(13,45)],'C');c.rect(12,51,13,5,'P')
    c.rect(37,34,4,24,'D');c.rect(35,34,18,3,'D');c.rect(47,37,8,17,'N');c.rect(49,44,4,8,'B')
    c.rect(59,42,12,16,'C');c.rect(61,50,8,6,'Y');d=int(t*12)%8;c.rect(63,49-d,3,3,'W')
    c.outline();return c


def frame_science(f,n):
    c=Canvas();t=f/n
    # Observation, experiment and evidence are linked as complementary scientific activities.
    c.rect(5,7,33,30,'W');c.rect(42,7,33,30,'W');c.rect(24,44,32,30,'W')
    c.rect(12,31,21,4,'D');line(c,[(17,31),(17,22),(25,16)],'N',5);poly(c,[(13,10),(20,8),(32,20),(26,25)],'B')
    poly(c,[(53,12),(62,12),(62,21),(69,31),(46,31),(53,21)],'C');c.rect(51,26,13,4,'G')
    line(c,[(29,51),(29,68),(51,68)],'D',2)
    for i,h in enumerate((5,11,15)):c.rect(33+i*6,67-h,4,h,('B','G','P')[i])
    d=round(2*sin(t*2*pi));line(c,[(38,20+d),(42,20+d)],'O',3);line(c,[(58,37),(51,44+d)],'O',3);line(c,[(24,44),(18,37-d)],'O',3)
    c.outline();return c


def frame_scientific(f,n):
    c=Canvas();t=f/n
    # A claim becomes scientifically supported through observation and recorded evidence.
    c.rect(8,5,64,70,'N');c.rect(11,8,58,64,'W');c.rect(17,13,46,5,'B')
    for i,(y,col) in enumerate(((25,'P'),(39,'B'),(53,'G'))):
        c.rect(17,y,12,10,col);c.rect(35,y+1,26,2,'D');c.rect(35,y+6,19,2,'N')
        if t>.15+i*.2:line(c,[(19,y+5),(22,y+8),(28,y+1)],'W',2)
    if t>.7:line(c,[(43,65),(48,69),(61,59)],'G',3)
    c.outline();return c


def frame_result(f,n):
    c=Canvas();t=f/n
    # A measurement produces a final numerical result on a readout.
    c.rect(9,8,62,64,'D');c.rect(14,13,52,30,'C');c.rect(17,16,46,24,'W')
    d=round(18*min(1,t*1.7));c.rect(20,33,40,4,'N');c.rect(20,33,10+d,4,'G')
    if t>.55:
        line(c,[(26,21),(35,21),(35,27),(26,27),(26,30),(35,30)],'D',2);line(c,[(45,21),(55,21),(50,30)],'D',2)
    c.rect(17,50,13,12,'B');c.rect(34,50,13,12,'G');c.rect(51,50,13,12,'P')
    if t>.65:line(c,[(35,55),(39,59),(46,51)],'W',2)
    c.outline();return c


def frame_sample(f,n):
    c=Canvas();t=f/n
    # A small specimen is taken from a larger collection for examination.
    c.rect(5,8,70,32,'T');c.rect(8,11,64,26,'L')
    for i,(x,y) in enumerate(((16,20),(32,20),(48,20),(64,20),(24,30),(40,30),(56,30))):
        if i!=4 or t<.2:c.rect(x-4,y-4,9,9,('G','g','B')[i%3])
    c.rect(22,51,36,22,'C');c.rect(26,55,28,14,'W')
    d=round(31*min(1,max(0,(t-.15)*1.8)));x=24+round(16*min(1,t*1.7));y=30+d
    c.rect(x-4,y-4,9,9,'g');line(c,[(x-5,y-5),(x-10,y-21)],'N',2);line(c,[(x+5,y-5),(x+10,y-21)],'N',2)
    c.outline();return c

SCHOOL_RESEARCH={
 'research':(frame_research,'Several sources are investigated and findings collected in a research notebook.'),
 'researcher':(frame_researcher,'A researcher examines a specimen and records observations.'),
 'experiment':(frame_experiment,'Two seedlings receive different amounts of light in a controlled experiment.'),
 'lab':(frame_lab,'A laboratory contains benches, scientific apparatus and glassware.'),
 'science':(frame_science,'Observation, experimentation and evidence are linked as scientific activities.'),
 'scientific':(frame_scientific,'A claim is supported by successive observations and recorded evidence.'),
 'result':(frame_result,'A measurement produces a final numerical result on a readout.'),
 'sample':(frame_sample,'A small specimen is selected from a larger collection for examination.'),
}
