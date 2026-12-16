"""Individually drawn everyday clothing. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_tshirt(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*2*pi))
    poly(c,[(27,9),(34,9),(40,16),(46,9),(53,9),(74,24),(63,41),(54,35),(57+d,73),(23+d,73),(26,35),(17,41),(6,24)],'B')
    poly(c,[(27,9),(34,9),(40,16),(46,9),(53,9),(47,20),(40,23),(33,20)],'b');line(c,[(28,68),(52+d,68)],'C',2);line(c,[(12,28),(21,34)],'C',2);line(c,[(59,34),(68,28)],'C',2);c.rect(30,29,10,9,'C');c.outline();return c


def frame_shirt(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*2*pi))
    poly(c,[(27,8),(53,8),(65,16),(74,61),(61,66),(54,33),(56+d,74),(24+d,74),(26,33),(19,66),(6,61),(15,16)],'W');poly(c,[(27,8),(40,19),(31,28),(24,15)],'N');poly(c,[(53,8),(40,19),(49,28),(56,15)],'N');line(c,[(40,19),(40+d,73)],'N',2)
    for y in range(28,69,9):c.rect(39+round(d*(y-19)/54),y,3,3,'B')
    c.rect(43,32,10,10,'C');c.rect(43,32,10,2,'N');line(c,[(9,55),(20,59)],'N',2);line(c,[(60,59),(71,55)],'N',2);c.outline();return c


def frame_trousers(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*2*pi))
    poly(c,[(19,6),(61,6),(64,22),(61+d,74),(43+d,74),(40,34),(37-d,74),(19-d,74),(16,22)],'D');c.rect(19,6,42,8,'N');c.rect(38,9,5,4,'Y');line(c,[(22,17),(31,24)],'N',2);line(c,[(58,17),(49,24)],'N',2);line(c,[(40,15),(40,30)],'N',1);line(c,[(26,32),(25-d,69)],'n',2);line(c,[(54,32),(55+d,69)],'n',2);c.outline();return c


def frame_jeans(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*2*pi))
    poly(c,[(17,6),(63,6),(65,24),(62+d,74),(44+d,74),(40,35),(36-d,74),(18-d,74),(15,24)],'B');c.rect(18,6,44,8,'b');c.rect(37,8,6,5,'Y');line(c,[(21,16),(24,23),(32,26)],'T',2);line(c,[(59,16),(56,23),(48,26)],'T',2);line(c,[(40,15),(40,31)],'b',2);line(c,[(19,27),(22-d,70)],'Y',1);line(c,[(61,27),(58+d,70)],'Y',1);c.rect(20-d,66,15,7,'C');c.rect(45+d,66,15,7,'C');c.rect(21,8,3,8,'C');c.rect(55,8,3,8,'C');c.outline();return c


def frame_dress(f,n):
    c=Canvas();t=f/n;d=round(3*sin(t*2*pi))
    poly(c,[(25,8),(33,8),(34,17),(40,21),(46,17),(47,8),(55,8),(55,31),(49,39),(72+d,73),(8+d,73),(31,39),(25,31)],'P');c.rect(31,35,18,6,'Y');poly(c,[(40,41),(47+d,72),(59+d,72),(48,43)],'p');line(c,[(30,43),(19+d,68)],'M',2);line(c,[(12+d,67),(68+d,67)],'M',3);c.outline();return c


def frame_skirt(f,n):
    c=Canvas();t=f/n;d=round(3*sin(t*2*pi))
    poly(c,[(23,14),(57,14),(73+d,67),(7+d,67)],'R');c.rect(23,14,34,8,'r');c.rect(37,17,6,3,'Y')
    for i in range(5):x=25+i*7;xx=11+i*14+d;line(c,[(x,24),(xx,64)],'M' if i%2==0 else 'r',3)
    line(c,[(9+d,63),(71+d,63)],'r',3);c.outline();return c


def frame_sweater(f,n):
    c=Canvas();t=f/n;d=round(sin(t*2*pi))
    poly(c,[(27,8),(35,8),(40,14),(45,8),(53,8),(65,16),(76,61),(64,67),(54,37),(56+d,74),(24+d,74),(26,37),(16,67),(4,61),(15,16)],'G');poly(c,[(27,8),(35,8),(40,14),(45,8),(53,8),(47,20),(33,20)],'g')
    for y in range(27,65,10):
        pts=[(28+i*4, y+(i%2)*4) for i in range(7)];line(c,pts,'L',2)
    c.rect(25+d,67,30,7,'g');line(c,[(6,56),(18,61)],'g',4);line(c,[(62,61),(74,56)],'g',4);c.outline();return c


def frame_jacket(f,n):
    c=Canvas();t=f/n;d=round(3*sin(t*pi))
    poly(c,[(27,8),(53,8),(65,16),(74,61),(62,66),(54,35),(56,74),(24,74),(26,35),(18,66),(6,61),(15,16)],'O');poly(c,[(28,9),(40,18),(52,9),(49,30),(40,23),(31,30)],'o');poly(c,[(36-d,24),(44+d,24),(44+d,73),(36-d,73)],'D');line(c,[(35-d,25),(35-d,72)],'Y',2);line(c,[(45+d,25),(45+d,72)],'Y',2);c.rect(33-d,27+d*4,5,5,'N');line(c,[(26,47),(33,54)],'o',3);line(c,[(54,47),(47,54)],'o',3);c.rect(25,68,31,6,'o');c.outline();return c

THINGS_CLOTHING={
 't-shirt':(frame_tshirt,'A short-sleeved cotton T-shirt has a round neckline and gently moving hem.'),
 'shirt':(frame_shirt,'A long-sleeved collared shirt has front buttons, cuffs and a chest pocket.'),
 'trousers':(frame_trousers,'Tailored trousers show a waistband, pockets and two full-length legs.'),
 'jeans':(frame_jeans,'Blue denim jeans have contrasting stitching, belt loops and rolled cuffs.'),
 'dress':(frame_dress,'A sleeveless dress combines a fitted bodice with a gently swaying full-length skirt.'),
 'skirt':(frame_skirt,'A separate pleated skirt hangs from its waistband and moves gently.'),
 'sweater':(frame_sweater,'A knitted long-sleeved sweater has a woven pattern and ribbed hem.'),
 'jacket':(frame_jacket,'A lightweight jacket has a front zip, collar and angled pockets.'),
}
