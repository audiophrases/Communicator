"""Individual beauty and style concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_beauty(f,n):
    c=Canvas();t=f/n
    # A flower opening into a symmetrical arrangement illustrates beauty without judging human appearance.
    line(c,[(40,72),(40,38)],'g',4);poly(c,[(40,62),(26,48),(12,48),(19,61),(30,66)],'G');poly(c,[(40,56),(52,43),(68,43),(61,56),(49,61)],'G');u=.7+.3*sin(t*pi)
    for i in range(8):
        a=i*pi/4-pi/2;dx=cos(a);dy=sin(a);px=-dy;py=dx;pts=[]
        for j in range(24):
            b=j*pi/12;r=16*u+12*u*cos(b);w=10*u*sin(b);pts.append((40+round(dx*r+px*w),34+round(dy*r+py*w)))
        poly(c,pts,'M' if i%2 else 'P');line(c,[(40+round(dx*9),34+round(dy*9)),(40+round(dx*21*u),34+round(dy*21*u))],'L',2)
    poly(c,[(40+round(10*cos(a*pi/12)),34+round(10*sin(a*pi/12))) for a in range(24)],'Y');c.rect(36,30,8,7,'O');c.rect(37,30,3,3,'L');c.outline();return c


def frame_style(f,n):
    c=Canvas();t=f/n
    # Three coordinated but distinctly different outfits express the idea of personal clothing style.
    c.rect(5,5,21,69,'L');c.rect(29,5,22,69,'W');c.rect(54,5,21,69,'N')
    for x,col,hair in ((15,'T','H'),(40,'E','h'),(64,'S','A')):
        c.rect(x-5,10,10,12,col);c.rect(x-5,10,10,4,hair);c.rect(x-3,16,2,2,'K');c.rect(x+2,16,2,2,'K')
    # Sporty: hoodie, joggers and trainers.
    poly(c,[(10,24),(20,24),(24,30),(22,42),(19,40),(19,48),(11,48),(11,40),(8,42),(6,30)],'G');line(c,[(11,25),(15,30),(19,25)],'Y',1);c.rect(10,48,5,18,'B');c.rect(16,48,5,18,'B');c.rect(7,65,8,5,'W');c.rect(16,65,9,5,'W')
    # Formal: contrasting lapels, tie and straight trousers.
    poly(c,[(34,24),(46,24),(50,31),(47,45),(45,42),(45,49),(35,49),(35,42),(32,45),(30,31)],'D');poly(c,[(35,24),(45,24),(40,36)],'W');poly(c,[(39,26),(41,26),(42,34),(40,37),(38,34)],'R');c.rect(35,49,5,17,'n');c.rect(41,49,5,17,'n');c.rect(32,65,8,5,'D');c.rect(41,65,8,5,'D')
    # Creative: patterned top, flared skirt and colourful boots.
    poly(c,[(59,24),(69,24),(74,29),(71,40),(68,38),(68,45),(60,45),(60,38),(57,40),(54,29)],'P');c.rect(60,31,8,3,'Y');c.rect(60,37,8,3,'M');poly(c,[(60,45),(68,45),(74,61),(54,61)],'R');c.rect(59,61,4,8,'O');c.rect(66,61,4,8,'O');c.rect(57,68,6,4,'H');c.rect(66,68,7,4,'H')
    # Each outfit is highlighted in turn without ranking it above the others.
    i=min(2,int(t*3));x=(5,29,54)[i];c.rect(x,5,21,2,'Y');c.rect(x,72,21,2,'Y');c.outline();return c

CLOTHES_FINAL={
 'beauty':(frame_beauty,'A flower unfolds into a symmetrical arrangement of colourful petals, illustrating beauty in nature.'),
 'style':(frame_style,'Three distinct clothing styles are highlighted in turn: sporty, formal and creative, without ranking them.'),
}
