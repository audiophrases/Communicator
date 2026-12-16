"""Individually authored legal and civic authority illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_law(f,n):
    c=Canvas();t=f/n
    # An open legal code with a balanced scale above it.
    poly(c,[(7,39),(28,34),(40,39),(52,34),(73,39),(73,70),(52,66),(40,71),(28,66),(7,70)],'W');line(c,[(40,39),(40,71)],'H',2)
    for y in range(44,63,5):c.rect(12,y,21,2,'N');c.rect(47,y,21,2,'N')
    c.rect(37,8,6,25,'T');c.rect(28,32,24,4,'H');c.rect(17,12,46,3,'Y');d=round(2*sin(t*2*pi))
    for x,s in ((19,1),(61,-1)):
        y=25+d*s;line(c,[(x,14),(x-8,y),(x+8,y),(x,14)],'H',1);poly(c,[(x-9,y),(x+9,y),(x+5,y+5),(x-5,y+5)],'Y')
    c.outline();return c


def frame_court(f,n):
    c=Canvas();t=f/n
    # Interior of a courtroom, with a judge and two separate counsel tables.
    c.rect(5,6,70,68,'L');c.rect(9,8,62,7,'T');c.rect(12,15,5,50,'N');c.rect(63,15,5,50,'N');c.rect(31,18,18,17,'E');c.rect(31,18,18,5,'h');c.rect(27,35,26,12,'K');c.rect(19,43,42,12,'H');c.rect(23,55,34,8,'T')
    for i,x in enumerate((16,64)):
        c.rect(x-5,49,11,10,'S' if i else 'E');c.rect(x-5,49,11,3,'H');c.rect(x-8,59,17,8,'B');c.rect(x-10,67,21,6,'T')
    d=round(3*sin(t*2*pi));line(c,[(49,39),(55,32+d)],'E',3);c.outline();return c


def frame_judge(f,n):
    c=Canvas();t=f/n
    # A fictional judge in a robe examines documents at the bench.
    c.rect(27,8,26,25,'S');c.rect(27,8,26,7,'N');c.rect(32,19,4,3,'D');c.rect(44,19,4,3,'D');c.rect(36,27,8,2,'H');poly(c,[(27,33),(53,33),(67,59),(13,59)],'K');poly(c,[(34,33),(46,33),(40,47)],'W');c.rect(8,57,64,16,'T');c.rect(15,50,27,14,'W');c.rect(19,54,18,2,'N');c.rect(19,59,14,2,'N');d=round(4*sin(t*2*pi));line(c,[(54,43),(60,48),(38,54+d)],'S',5);line(c,[(38,48+d),(31,58+d)],'D',2);c.outline();return c


def frame_legal(f,n):
    c=Canvas();t=f/n
    # A permit is checked and marked as complying with the rules.
    c.rect(12,7,56,66,'W');c.rect(12,7,56,9,'B');c.rect(19,22,42,4,'N');c.rect(19,31,34,3,'N');c.rect(19,39,39,3,'N');c.rect(20,49,13,16,'T');c.rect(23,52,7,5,'Y');u=min(1,t*1.35);d=round(13*u);line(c,[(41,52),(47,59),(47+round(13*u),59-d)],'G',5);c.outline();return c


def frame_illegal(f,n):
    c=Canvas();t=f/n
    # A car crosses a clearly marked prohibited-entry boundary.
    c.rect(7,7,66,66,'N');c.rect(7,7,66,19,'L');c.rect(7,54,66,19,'L');c.rect(49,8,3,29,'D');poly(c,[(50+round(12*cos(a*pi/12)),18+round(12*sin(a*pi/12))) for a in range(24)],'R');c.rect(42,16,17,5,'W');line(c,[(39,26),(39,53)],'W',3);u=min(1,t*1.35);x=8+round(37*u);c.rect(x,39,24,11,'B');poly(c,[(x+4,39),(x+8,32),(x+17,32),(x+21,39)],'B');c.rect(x+9,34,8,5,'C');c.rect(x+3,48,5,6,'K');c.rect(x+16,48,5,6,'K');c.outline();return c


def frame_authority(f,n):
    c=Canvas();t=f/n
    # An authorised official directs people using an official badge and a raised hand.
    c.rect(27,7,23,23,'E');c.rect(27,7,23,6,'h');c.rect(32,17,3,3,'D');c.rect(43,17,3,3,'D');c.rect(35,25,7,2,'H');c.rect(21,30,35,32,'B');c.rect(24,62,12,11,'D');c.rect(42,62,12,11,'D');poly(c,[(43,35),(50,35),(51,42),(47,46),(42,42)],'Y');d=round(3*sin(t*2*pi));line(c,[(23,34),(15,29),(15,15+d)],'E',5);c.rect(9,9+d,12,12,'E')
    for i in range(4):c.rect(9+i*3,5+d,2,8,'E')
    line(c,[(54,35),(62,46),(60,56)],'E',5);c.outline();return c


def frame_policy(f,n):
    c=Canvas();t=f/n
    # A set of organisational rules is displayed and consulted.
    c.rect(7,6,47,67,'W');c.rect(7,6,47,10,'B');k=min(3,int(t*4))
    for i in range(4):
        y=22+i*12;c.rect(12,y,6,6,'Y' if i==k else 'N');c.rect(23,y+1,25,2,'D');c.rect(23,y+5,18,2,'N')
    c.rect(58,28,14,16,'S');c.rect(58,28,14,5,'A');c.rect(55,44,19,28,'P');line(c,[(56,48),(49,43),(43,25+k*12)],'S',4);c.outline();return c


def frame_official(f,n):
    c=Canvas();t=f/n
    # An authorised document receives an institutional seal.
    c.rect(11,7,58,66,'W');c.rect(11,7,58,9,'B');c.rect(19,22,42,4,'N');c.rect(19,32,35,3,'N');c.rect(19,40,39,3,'N');u=min(1,t*1.5);y=10+round(35*u);c.rect(47,y,13,10,'H');c.rect(43,y+10,21,7,'T')
    if u>.95:
        poly(c,[(26+round(10*cos(a*pi/12)),59+round(10*sin(a*pi/12))) for a in range(24)],'R');poly(c,[(26+round(6*cos(a*pi/12)),59+round(6*sin(a*pi/12))) for a in range(24)],'W');c.rect(24,56,5,6,'R')
    c.outline();return c

SOCIETY_LAW={
 'law':(frame_law,'An open legal code and a balanced scale represent law.'),
 'court':(frame_court,'A courtroom contains a judicial bench and counsel tables.'),
 'judge':(frame_judge,'A judge examines a document from the judicial bench.'),
 'legal':(frame_legal,'A document is marked as complying with the applicable rules.'),
 'illegal':(frame_illegal,'A vehicle crosses a clearly prohibited entry boundary.'),
 'authority':(frame_authority,'An authorised official directs people using a raised hand.'),
 'policy':(frame_policy,'A person consults an organisation’s written set of rules.'),
 'official':(frame_official,'An institutional seal authenticates a document.'),
}
