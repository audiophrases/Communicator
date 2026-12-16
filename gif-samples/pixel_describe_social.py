"""Distinct semantic illustrations for social qualities and emotions. Visual review pending."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_generous(f,n):
    c=Canvas();t=f/n
    # One person gives several possessions to another rather than keeping them.
    draw_portrait(c,21,6,shirt='G',shirt_sh='g',hair='H',expr='neutral')
    draw_portrait(c,59,6,shirt='P',shirt_sh='p',hair='A',expr='neutral')
    line(c,[(13,37),(20,41),(27,37)],'K',2);line(c,[(52,37),(59,41),(66,37)],'K',2)
    poly(c,[(4,55),(15,48),(28,51),(35,57),(29,64),(15,65),(4,68)],'S')
    poly(c,[(76,55),(66,48),(53,51),(46,57),(52,64),(65,65),(76,68)],'E')
    for i,col in enumerate(('R','B','Y')):
        x=15+round(37*min(1,max(0,t*2-i*.25)));y=49+i*7
        c.rect(x,y,10,9,col);c.rect(x+4,y,2,9,'W')
    c.outline();return c


def frame_gentle(f,n):
    c=Canvas();t=f/n
    # An open palm softly strokes a small sleeping kitten.
    poly(c,[(16,47),(12,34),(15,23),(24,30),(38,30),(47,23),(50,36),(45,49),(39,53)],'T')
    poly(c,[(40,48),(54,41),(68,47),(72,61),(65,69),(29,69),(22,59)],'T')
    line(c,[(65,63),(74,55),(74,47)],'t',5)
    line(c,[(20,39),(25,42),(30,39)],'K',2);line(c,[(34,39),(39,42),(44,39)],'K',2)
    c.rect(30,46,5,3,'M');line(c,[(30,49),(32,52),(35,49)],'t',2)
    d=round(4*sin(t*2*pi));poly(c,[(76,7),(76,20),(55+d,24),(41+d,32),(32+d,31),(28+d,25),(34+d,20),(46+d,14),(57,7)],'S')
    line(c,[(38+d,23),(51+d,17)],'s',2)
    c.outline();return c


def frame_grateful(f,n):
    c=Canvas();t=f/n
    # A recipient holds a gift and puts a hand over their heart in thanks.
    draw_portrait(c,40,5,shirt='B',shirt_sh='b',hair='h',expr='neutral')
    line(c,[(24,25),(29,22),(34,25)],'K',2);line(c,[(47,25),(52,22),(57,25)],'K',2)
    line(c,[(31,37),(40,42),(49,37)],'K',3)
    c.rect(12,54,23,19,'R');c.rect(9,50,29,6,'r');c.rect(21,50,5,23,'Y')
    line(c,[(24,50),(15,44),(15,49),(24,50),(33,44),(33,49),(24,50)],'Y',2)
    poly(c,[(61,71),(54,57),(45,50),(39,53),(41,60),(50,63),(53,73)],'S')
    d=round(2*sin(t*2*pi));poly(c,[(64,12+d),(59,7+d),(55,12+d),(57,18+d),(64,24+d),(71,18+d),(73,12+d),(69,7+d)],'M')
    c.outline();return c


def frame_glad(f,n):
    c=Canvas();t=f/n
    # A face changes from neutral to smiling on receiving good news.
    draw_portrait(c,40,9,shirt='G',shirt_sh='g',hair='A',expr='neutral')
    if t<.25:
        c.rect(33,39,14,3,'K')
    else:
        line(c,[(23,27),(29,24),(35,27)],'K',3);line(c,[(45,27),(51,24),(57,27)],'K',3)
        poly(c,[(28,39),(52,39),(47,48),(40,51),(33,48)],'K');c.rect(33,40,14,4,'W')
    c.rect(14,58,52,16,'W');c.rect(19,63,18,3,'N');c.rect(19,69,13,2,'N')
    if t>.25:line(c,[(46,64),(51,69),(60,59)],'G',3)
    c.outline();return c


def frame_helpful(f,n):
    c=Canvas();t=f/n
    # One person steadies a heavy box while another supports it from below.
    for x,col,hair in ((19,'G','H'),(61,'B','h')):
        poly(c,[(x-8,9),(x+8,9),(x+13,17),(x+13,27),(x+6,34),(x-6,34),(x-13,27),(x-13,17)],'S')
        c.rect(x-11,9,22,6,hair);c.rect(x-5,21,4,3,'K');c.rect(x+4,21,4,3,'K')
        c.rect(x-11,34,22,22,col);line(c,[(x-6,55),(x-6,71)],'D',6);line(c,[(x+6,55),(x+6,71)],'D',6)
    y=36-round(6*min(1,t*3));c.rect(28,y,24,24,'T');c.rect(37,y,6,24,'Y');c.rect(28,y+19,24,5,'t')
    line(c,[(25,39),(30,y+22)],'S',5);line(c,[(55,39),(49,y+22)],'E',5)
    c.outline();return c


def frame_honest(f,n):
    c=Canvas();t=f/n
    # A finder returns a lost wallet to its owner.
    draw_portrait(c,21,8,shirt='C',shirt_sh='c',hair='A',expr='neutral')
    draw_portrait(c,59,8,shirt='P',shirt_sh='p',hair='H',expr='neutral')
    line(c,[(51,40),(59,44),(67,40)],'K',2)
    poly(c,[(3,56),(16,50),(29,55),(34,62),(26,67),(13,66),(3,72)],'S')
    poly(c,[(77,56),(64,50),(51,55),(46,62),(54,67),(67,66),(77,72)],'E')
    x=18+round(24*t);c.rect(x,49,22,15,'H');c.rect(x,49,22,4,'T');c.rect(x+15,55,7,5,'t');c.rect(x+17,56,3,3,'Y')
    if t>.65:line(c,[(30,8),(36,14),(47,3)],'G',3)
    c.outline();return c


def frame_lazy(f,n):
    c=Canvas();t=f/n
    # A reclining person ignores a broom and a pile of unfinished chores.
    poly(c,[(5,40),(14,40),(14,51),(53,51),(53,40),(63,40),(67,55),(67,69),(5,69)],'P')
    c.rect(8,64,56,5,'p');c.rect(9,69,5,6,'D');c.rect(57,69,5,6,'D')
    poly(c,[(11,29),(19,23),(30,23),(38,30),(36,40),(27,45),(16,42)],'S')
    c.rect(12,25,23,6,'H');line(c,[(20,34),(24,37),(28,34)],'K',2)
    poly(c,[(34,39),(47,38),(53,48),(37,55),(24,49)],'B')
    d=round(sin(t*2*pi));line(c,[(47,46+d),(56,48+d),(60,56)],'D',7)
    line(c,[(72,12),(69,60)],'T',3);poly(c,[(62,58),(75,58),(77,70),(60,70)],'Y')
    c.rect(44,8,15,12,'W');c.rect(47,11,8,2,'N');c.rect(47,15,8,2,'N')
    c.outline();return c


def frame_fascinating(f,n):
    c=Canvas();t=f/n
    # An observer is absorbed in watching Saturn through a telescope.
    poly(c,[(49,8),(61,8),(70,17),(70,29),(61,38),(49,38),(40,29),(40,17)],'Y')
    line(c,[(35,30),(42,24),(55,19),(69,17),(76,20),(70,27),(55,33),(40,35),(35,30)],'O',3)
    poly(c,[(11,48),(20,39),(31,39),(38,47),(38,57),(29,65),(18,64),(11,56)],'E')
    c.rect(12,41,23,6,'h');c.rect(30,49,5,4,'K')
    poly(c,[(30,44),(45,31),(52,39),(37,52)],'B');line(c,[(37,54),(37,73)],'D',3);line(c,[(37,59),(26,73)],'D',3);line(c,[(37,59),(49,73)],'D',3)
    d=round(2*sin(t*2*pi));line(c,[(21,11-d),(21,21+d)],'Y',2);line(c,[(16-d,16),(26+d,16)],'Y',2)
    c.outline();return c

SOCIAL={
 'generous':(frame_generous,'A person gives multiple possessions to someone else.'),
 'gentle':(frame_gentle,'An open hand softly strokes a resting kitten.'),
 'grateful':(frame_grateful,'A gift recipient smiles and places a hand over their heart in thanks.'),
 'glad':(frame_glad,'A neutral expression becomes a smile after receiving good news.'),
 'helpful':(frame_helpful,'Two people cooperate to lift and support a heavy box.'),
 'honest':(frame_honest,'A person returns a lost wallet to its owner.'),
 'lazy':(frame_lazy,'A person reclines on a sofa while chores remain unfinished.'),
 'fascinating':(frame_fascinating,'An observer is absorbed in an extraordinary planetary view through a telescope.'),
}
