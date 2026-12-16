"""Individually drawn Andean national flags. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_languages_western_europe import cloth
from math import sin,pi,cos


def frame_bolivia(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,14,'R');c.rect(0,14,w,14,'Y');c.rect(0,28,w,14,'G')
    return cloth(Canvas(),f,n,60,42,paint)


def frame_peru(f,n):
    def paint(c,w,h):
        c.rect(0,0,20,h,'R');c.rect(20,0,20,h,'W');c.rect(40,0,20,h,'R')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_ecuador(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,20,'Y');c.rect(0,20,w,10,'b');c.rect(0,30,w,10,'R')
        # Distinctive central shield: condor, mountain, river and surrounding flags.
        poly(c,[(19,18),(14,10),(24,13),(28,11),(30,14),(33,11),(37,13),(46,10),(41,18),(35,18),(30,21),(25,18)],'H')
        poly(c,[(22,17),(38,17),(40,22),(37,29),(30,32),(23,29),(20,22)],'O')
        poly(c,[(24,18),(36,18),(37,24),(34,29),(26,29),(23,24)],'C')
        poly(c,[(24,24),(29,19),(35,24)],'N');poly(c,[(27,21),(29,19),(31,21)],'W');poly(c,[(24,25),(36,25),(34,29),(26,29)],'B');c.rect(27,26,6,2,'T');c.rect(29,23,1,3,'H')
        for s in (-1,1):
            x=30+s*12;line(c,[(x,17),(30+s*5,33)],'H',1);c.rect(x-2,18,4,4,'Y');c.rect(x-2,22,4,2,'B');c.rect(x-2,24,4,2,'R')
    return cloth(Canvas(),f,n,60,40,paint)

LANGUAGES_ANDES={
 'bolivia':(frame_bolivia,'Bolivian civil flag with horizontal red, yellow and green bands.'),
 'peru':(frame_peru,'Peruvian civil flag with vertical red, white and red bands.'),
 'ecuador':(frame_ecuador,'Ecuadorian national flag with yellow, blue and red bands and a simplified central coat of arms.'),
}
