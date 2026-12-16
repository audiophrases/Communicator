"""Remaining grammatical and adverbial concepts, individually designed. Visual review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_any_more(f,n):
    c=Canvas();t=f/n
    # A formerly operating radio stops playing: no sound anymore.
    c.rect(8,29,53,39,'T');c.rect(12,33,45,12,'N');c.rect(16,37,35,3,'D');c.rect(19,35,3,7,'R')
    c.rect(14,49,26,15,'D')
    for y in range(52,63,4):c.rect(17,y,20,1,'N')
    c.rect(44,49,12,12,'B');c.rect(48,52,4,6,'W')
    if t<.45:
        d=round(4*sin(t*4*pi));line(c,[(62,39),(68,47+d),(62,55)],'O',3);line(c,[(70,33),(77,47+d),(70,61)],'O',3)
    else:
        line(c,[(62,39),(76,56)],'R',3);line(c,[(76,39),(62,56)],'R',3)
    c.outline();return c


def frame_naturally(f,n):
    c=Canvas();t=f/n
    # Water flows downhill naturally, without a pump or human intervention.
    poly(c,[(5,24),(26,24),(49,47),(75,47),(75,74),(5,74)],'T')
    line(c,[(5,24),(26,24),(49,47),(75,47)],'G',4)
    poly(c,[(5,15),(28,15),(52,38),(75,38),(75,46),(49,46),(25,23),(5,23)],'B')
    for i in range(4):
        x=6+int((t*42+i*17)%64);y=19 if x<26 else (19+x-26 if x<49 else 42)
        line(c,[(x,y),(x+5,y+2 if 26<=x<49 else y)],'C',2)
    c.outline();return c


def frame_obviously(f,n):
    c=Canvas();t=f/n
    # A large wet umbrella and water droplets make the cause of the puddle evident.
    poly(c,[(8,34),(12,23),(24,13),(39,10),(54,13),(67,23),(72,34),(55,30),(40,34),(25,30)],'R')
    line(c,[(40,9),(40,60),(34,65),(28,60),(28,56)],'D',3)
    for i,x in enumerate((14,25,54,66)):
        y=36+int((t*25+i*7)%23);c.rect(x,y,3,6,'C')
    w=15+round(12*t);poly(c,[(40-w,68),(40+w,68),(48+w,73),(32-w,73)],'B')
    line(c,[(61,7),(61,15)],'O',3);c.rect(60,19,3,3,'O')
    c.outline();return c


def frame_personally(f,n):
    c=Canvas();t=f/n
    # One speaker expresses their own preference by pointing toward their chest.
    poly(c,[(15,8),(36,8),(44,16),(44,32),(36,42),(15,42),(7,32),(7,16)],'S')
    c.rect(11,8,29,7,'H');c.rect(16,24,4,4,'K');c.rect(31,24,4,4,'K');line(c,[(17,34),(25,38),(33,34)],'K',2)
    c.rect(9,42,35,31,'B');d=round(5*sin(t*pi));line(c,[(40,61),(49,51),(31+d,53)],'S',6)
    poly(c,[(48,8),(73,8),(77,14),(77,32),(71,38),(60,38),(49,45),(52,38),(48,32)],'W')
    poly(c,[(63,19),(58,15),(53,18),(53,24),(63,33),(73,24),(73,18),(68,15)],'R')
    c.outline();return c


def frame_rather(f,n):
    c=Canvas();t=f/n
    # A thermometer indicates a fairly warm, but not extreme, temperature.
    c.rect(29,8,22,54,'N');c.rect(35,12,10,49,'W')
    poly(c,[(29,52),(51,52),(57,59),(57,67),(50,74),(30,74),(23,67),(23,59)],'N')
    poly(c,[(33,55),(47,55),(51,61),(51,66),(45,70),(35,70),(29,66),(29,61)],'O')
    h=28+round(3*sin(t*2*pi));c.rect(38,60-h,4,h,'O')
    for y in range(16,57,8):c.rect(51,y,7,2,'D')
    poly(c,[(64,29),(75,35),(64,41)],'O');c.outline();return c


def frame_simply(f,n):
    c=Canvas();t=f/n
    # One uncomplicated action opens a container: lift its lid directly.
    c.rect(15,35,50,37,'B');c.rect(20,40,40,27,'b')
    d=round(23*min(1,t*1.6));c.rect(11,29-d,58,9,'C');c.rect(32,23-d,16,6,'D')
    line(c,[(72,42),(72,18)],'G',3);poly(c,[(66,21),(72,10),(78,21)],'G')
    c.outline();return c


def frame_such(f,n):
    c=Canvas();t=f/n
    # A specific striking example demonstrates 'such a large fish'.
    x=39;y=37
    poly(c,[(10,y),(21,y-20),(48,y-23),(67,y-9),(72,y),(67,y+9),(48,y+23),(21,y+20)],'B')
    d=round(4*sin(t*2*pi));poly(c,[(12,y),(3,y-17+d),(3,y+17+d)],'C');c.rect(57,y-8,6,6,'K')
    poly(c,[(28,y),(39,y-9),(41,y+8)],'C')
    c.rect(4,67,72,5,'T');line(c,[(8,63),(8,73)],'H',2);line(c,[(72,63),(72,73)],'H',2)
    c.outline();return c


def frame_whatever(f,n):
    c=Canvas();t=f/n
    # Any item from a varied selection is acceptable, without a fixed preference.
    c.rect(5,43,70,30,'T');c.rect(8,46,64,23,'L')
    c.rect(12,49,14,14,'B');poly(c,[(40,48),(50,63),(30,63)],'G')
    poly(c,[(57,49),(67,49),(71,55),(67,64),(57,64),(53,55)],'R')
    x=(19,40,62)[int(t*3)];poly(c,[(x-5,8),(x+5,8),(x+5,24),(x+12,24),(x,38),(x-12,24),(x-5,24)],'O')
    line(c,[(x-7,75),(x-2,78),(x+7,70)],'G',2)
    c.outline();return c

FINAL_ADVERBS={
 'any more':(frame_any_more,'A radio stops playing; illustrates the negative anymore sense, ja no.'),
 'naturally':(frame_naturally,'Water flows downhill without intervention.'),
 'obviously':(frame_obviously,'A dripping umbrella makes the source of a puddle evident.'),
 'personally':(frame_personally,'A speaker points to their own chest while expressing a personal preference.'),
 'rather':(frame_rather,'A thermometer indicates a moderately warm temperature.'),
 'simply':(frame_simply,'A container opens through the single uncomplicated action of lifting its lid.'),
 'such':(frame_such,'An exceptionally large fish serves as an emphatic example.'),
 'whatever':(frame_whatever,'Any of three different items is an acceptable choice.'),
}
