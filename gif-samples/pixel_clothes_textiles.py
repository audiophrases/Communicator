"""Individual textile and garment-handling illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cloth(f,n):
    c=Canvas();t=f/n
    # A loose woven square of fabric bends into soft folds between two fingertips.
    d=round(4*sin(t*2*pi));poly(c,[(12,17),(65,17),(68,36),(62,52+d),(66,68),(45,64+d),(25,70),(11,61),(17,42)],'P');poly(c,[(12,17),(27,21),(23,40),(31,60),(25,70),(11,61),(17,42)],'p');poly(c,[(42,18),(48,38),(43,53+d),(45,64+d),(54,66),(53,44),(58,17)],'M');
    for i in range(5):line(c,[(20+i*9,24),(22+i*8,33),(19+i*9,44+d//2)],'M',1)
    c.rect(8,10,14,9,'S');c.rect(58,10,14,9,'E');c.outline();return c


def frame_cotton(f,n):
    c=Canvas();t=f/n
    # A cotton plant has distinctive open white bolls emerging from brown husks.
    d=round(2*sin(t*2*pi));line(c,[(39,73),(39,45),(35,18+d)],'g',4);line(c,[(39,52),(20,38+d)],'g',3);line(c,[(39,46),(60,29-d)],'g',3);poly(c,[(37,57),(21,49),(9,53),(17,64),(31,65)],'G');poly(c,[(40,60),(51,48),(70,49),(64,61),(53,66)],'G')
    for x,y in ((35,17+d),(19,36+d),(60,28-d)):
        poly(c,[(x-12,y+4),(x-7,y+13),(x+7,y+13),(x+12,y+4),(x,y+8)],'H')
        for xx,yy,r in ((x-6,y,8),(x+6,y,8),(x,y-6,9)):
            poly(c,[(xx+round(r*cos(a*pi/12)),yy+round(r*sin(a*pi/12))) for a in range(24)],'W');line(c,[(xx-r//2,yy+3),(xx,yy+5),(xx+r//2,yy+3)],'N',1)
    c.outline();return c


def frame_wool(f,n):
    c=Canvas();t=f/n
    # A ball of wool has curved yarn strands; the loose end unwinds gently.
    poly(c,[(13,34),(22,18),(40,12),(57,18),(68,31),(70,48),(59,62),(42,68),(25,63),(12,49)],'P');poly(c,[(22,18),(40,12),(57,18),(63,29),(47,26),(31,29),(17,40)],'M');
    for i in range(5):line(c,[(19+i*7,22+i*2),(24+i*7,36),(40+i*4,51),(56+i*2,59-i*2)],'p',3)
    for i in range(4):line(c,[(15,40+i*4),(28,34+i*7),(45,33+i*7),(66,38+i*4)],'M',2)
    d=round(4*sin(t*2*pi));line(c,[(58,55),(69,60),(73,68),(65,73),(51+d,70)],'P',4);c.outline();return c


def frame_leather(f,n):
    c=Canvas();t=f/n
    # A brown leather swatch shows a grain texture, cut edge and flexible turned corner.
    d=round(4*sin(t*2*pi));poly(c,[(10,15),(60,10),(73,23),(66,66),(22,73),(8,58)],'H');poly(c,[(12,18),(59,13),(68,25),(61,62),(23,69),(12,56)],'T');
    for i in range(23):x=16+(i*19)%45;y=22+(i*13)%39;line(c,[(x,y),(x+2,y-2),(x+4,y)],'H',1)
    poly(c,[(46,64),(59,45-d),(66,44-d),(66,66),(53,73)],'L');poly(c,[(46,64),(59,45-d),(57,61),(53,73)],'H');line(c,[(13,20),(11,54),(23,67)],'L',2);c.outline();return c


def frame_fasten(f,n):
    c=Canvas();t=f/n
    # A shirt button passes through its matching buttonhole, joining two garment edges.
    c.rect(6,7,30,66,'B');c.rect(44,7,30,66,'B');u=min(1,max(0,(t-.15)*1.6));x=44-round(13*u);c.rect(x,7,74-x,66,'b');c.rect(x,7,5,66,'C');c.rect(25,34,11,4,'D');c.rect(24,33,13,1,'C');bx=46-round(14*u);poly(c,[(bx+round(8*cos(a*pi/12)),36+round(8*sin(a*pi/12))) for a in range(24)],'Y');c.rect(bx-3,34,2,2,'H');c.rect(bx+2,34,2,2,'H');line(c,[(bx-2,35),(bx+3,35)],'T',1);poly(c,[(57,40),(67,38),(74,45),(68,52),(55,49),(bx+5,41),(bx+6,37)],'S');c.outline();return c


def frame_fold(f,n):
    c=Canvas();t=f/n
    # A flat towel is folded in half along a visible central crease.
    poly(c,[(8,20),(72,20),(72,65),(8,65)],'C');c.rect(8,20,64,5,'B');c.rect(8,60,64,5,'B');line(c,[(40,25),(40,60)],'b',2);u=min(1,t*1.3);a=u*pi;x=40-round(32*cos(a));y=round(12*sin(a));poly(c,[(40,20),(x,20-y),(x,65-y),(40,65)],'B' if u>.5 else 'C');line(c,[(40,22),(x,22-y)],'b',3);line(c,[(40,63),(x,63-y)],'b',3);c.outline();return c


def frame_hang(f,n):
    c=Canvas();t=f/n
    # A shirt on a hanger rises until its hook rests on the horizontal clothes rail.
    c.rect(5,12,70,6,'N');d=round(12*(1-min(1,t*1.5)));line(c,[(40,27+d),(40,18+d),(45,12+d),(42,7+d),(36,8+d),(34,12+d)],'H',3);line(c,[(40,27+d),(16,39+d),(64,39+d),(40,27+d)],'T',3);poly(c,[(15,37+d),(29,30+d),(40,37+d),(51,30+d),(65,37+d),(73,48+d),(61,54+d),(55,46+d),(55,62+d),(25,62+d),(25,46+d),(19,54+d),(7,48+d)],'G');line(c,[(29,31+d),(40,41+d),(51,31+d)],'Y',2);c.rect(44,46+d,8,7,'g');c.outline();return c


def frame_tight(f,n):
    c=Canvas();t=f/n
    # A narrow waistband visibly compresses a soft fabric-covered waist.
    d=round(4*min(1,t*1.5));poly(c,[(15,6),(65,6),(61,25),(55-d,39),(62,56),(66,74),(14,74),(18,56),(25+d,39),(19,25)],'L');poly(c,[(15,6),(65,6),(61,25),(55-d,39),(25+d,39),(19,25)],'G');poly(c,[(25+d,39),(55-d,39),(62,56),(66,74),(14,74),(18,56)],'B');c.rect(22+d,34,36-2*d,10,'H');c.rect(35,34,10,10,'Y');c.rect(38,37,4,4,'D');
    for s in (-1,1):
        x=40+s*(32-d);poly(c,[(x,30),(x-s*7,30),(x-s*7,25),(x-s*15,39),(x-s*7,53),(x-s*7,48),(x,48)],'O')
    c.outline();return c

CLOTHES_TEXTILES={
 'cloth':(frame_cloth,'A loose woven fabric square bends into soft folds between fingertips.'),
 'cotton':(frame_cotton,'A cotton plant has three open white cotton bolls in brown husks.'),
 'wool':(frame_wool,'A ball of wool yarn displays curved strands and a gently moving loose end.'),
 'leather':(frame_leather,'A brown leather swatch displays its grain and a flexible turned corner.'),
 'fasten':(frame_fasten,'A button passes through a matching buttonhole to join two garment edges.'),
 'fold':(frame_fold,'A flat towel folds in half along a central crease.'),
 'hang':(frame_hang,'A shirt on a hanger is lifted to a clothes rail.'),
 'tight':(frame_tight,'A narrow waistband compresses the waist, emphasizing a tight fit.'),
}
