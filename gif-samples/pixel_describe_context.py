"""Distinct semantic illustrations for location, context and everyday descriptions."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_indoor(f,n):
    c=Canvas();t=f/n
    # Cutaway sports hall protects an indoor basketball court from the rain.
    poly(c,[(5,25),(40,6),(75,25),(75,73),(5,73)],'N')
    c.rect(10,30,60,37,'L');c.rect(10,62,60,5,'T')
    poly(c,[(5,25),(40,6),(75,25),(69,29),(40,14),(11,29)],'B')
    c.rect(52,33,12,10,'W');c.rect(49,43,15,3,'R');line(c,[(51,46),(54,53),(61,53),(64,46)],'N',2)
    x=27+round(21*t);y=54-round(16*sin(t*pi));c.rect(x-4,y-4,9,9,'O');line(c,[(x,y-3),(x,y+3)],'o',1)
    c.outline();return c


def frame_indoors(f,n):
    c=Canvas();t=f/n
    # A person crosses a threshold into the sheltered interior of a house.
    c.rect(30,27,45,46,'T');poly(c,[(23,27),(52,5),(78,27)],'R')
    c.rect(39,37,23,36,'D');c.rect(65,35,7,10,'C')
    x=16+round(32*t);c.rect(x-5,28,12,12,'S');c.rect(x-5,27,12,4,'H');c.rect(x-7,40,16,19,'G')
    d=round(4*sin(t*4*pi));line(c,[(x-3,58),(x-5+d,70)],'D',5);line(c,[(x+5,58),(x+6-d,70)],'D',5)
    if t<.7:
        for a,b in [(6,11),(18,17),(10,32)]:line(c,[(a,b),(a-3,b+7)],'C',2)
    c.outline();return c


def frame_convenient(f,n):
    c=Canvas();t=f/n
    # A shop is immediately beside a home, making the journey quick and easy.
    c.rect(6,29,25,32,'T');poly(c,[(3,29),(18,15),(34,29)],'R');c.rect(15,43,9,18,'D')
    c.rect(45,28,30,33,'W');c.rect(43,21,34,10,'B');c.rect(50,37,10,12,'C');c.rect(63,37,8,24,'D')
    for x in (45,55,65):c.rect(x,22,5,8,'W')
    c.rect(4,64,72,5,'N');x=29+round(10*t);c.rect(x,39,7,8,'S');c.rect(x-1,47,9,10,'G');line(c,[(x+1,57),(x-2,64)],'D',3);line(c,[(x+6,57),(x+8,64)],'D',3)
    line(c,[(31,73),(44,73)],'O',2);poly(c,[(44,69),(50,73),(44,77)],'O')
    c.outline();return c


def frame_familiar(f,n):
    c=Canvas();t=f/n
    # A repeated route leads to a recognisable home and its distinctive tree.
    c.rect(38,23,35,37,'T');poly(c,[(34,23),(55,7),(77,23)],'R');c.rect(51,39,10,21,'B');c.rect(42,29,8,8,'C')
    c.rect(26,35,5,23,'H');poly(c,[(16,33),(19,20),(29,15),(39,22),(40,35),(30,41)],'G')
    line(c,[(6,72),(20,61),(38,67),(56,60)],'N',6)
    x=9+round(22*t);y=48-round(4*t);c.rect(x-4,y-10,9,9,'E');c.rect(x-4,y-11,9,3,'h');c.rect(x-5,y-1,11,12,'P')
    d=round(3*sin(t*4*pi));line(c,[(x-2,y+11),(x-4+d,y+19)],'D',4);line(c,[(x+4,y+11),(x+6-d,y+19)],'D',4)
    c.outline();return c


def frame_common(f,n):
    c=Canvas();t=f/n
    # Many ordinary round buttons repeat, contrasting with one unusual star-shaped button.
    for j in range(3):
        for i in range(3):
            x=15+i*25;y=15+j*25
            if i==2 and j==2:
                pts=[]
                for k in range(10):
                    a=-pi/2+k*pi/5;r=10 if k%2==0 else 4;pts.append((x+round(r*cos(a)),y+round(r*sin(a))))
                poly(c,pts,'Y')
            else:
                poly(c,[(x-9,y-5),(x-5,y-9),(x+5,y-9),(x+9,y-5),(x+9,y+5),(x+5,y+9),(x-5,y+9),(x-9,y+5)],'B')
                c.rect(x-4,y-2,3,3,'D');c.rect(x+2,y-2,3,3,'D')
                if j*3+i==int(t*8):c.rect(x-5,y-6,10,2,'W')
    c.outline();return c


def frame_formal(f,n):
    c=Canvas();t=f/n
    # Formal suit with crisp lapels, white shirt and straightened tie.
    poly(c,[(29,7),(51,7),(56,15),(54,25),(47,30),(33,30),(26,25),(24,15)],'E')
    c.rect(26,7,28,7,'h');c.rect(32,19,4,3,'K');c.rect(45,19,4,3,'K')
    poly(c,[(32,30),(19,33),(9,45),(8,73),(72,73),(71,45),(61,33),(48,30)],'D')
    poly(c,[(30,31),(40,36),(50,31),(47,65),(33,65)],'W')
    poly(c,[(19,33),(29,31),(38,61),(24,49),(28,43)],'n');poly(c,[(61,33),(51,31),(42,61),(56,49),(52,43)],'n')
    d=round(2*sin(t*2*pi));poly(c,[(37,38),(43,38),(42,44),(45+d,59),(40+d,64),(35+d,59),(38,44)],'R')
    c.rect(56,54,10,3,'W');c.outline();return c


def frame_informal(f,n):
    c=Canvas();t=f/n
    # Relaxed hoodie, drawstrings, jeans and casual sneakers.
    poly(c,[(28,8),(52,8),(57,18),(55,28),(47,34),(33,34),(25,28),(23,18)],'S')
    c.rect(25,8,30,7,'H');c.rect(31,21,4,3,'K');c.rect(45,21,4,3,'K')
    poly(c,[(29,29),(17,34),(8,48),(17,55),(24,44),(24,58),(56,58),(56,44),(63,55),(72,48),(63,34),(51,29)],'G')
    poly(c,[(29,29),(40,40),(51,29),(49,38),(40,44),(31,38)],'g')
    d=round(2*sin(t*2*pi));line(c,[(35,39),(33+d,48)],'W',2);line(c,[(45,39),(47-d,48)],'W',2)
    c.rect(33,48,14,7,'g');c.rect(25,58,14,12,'B');c.rect(41,58,14,12,'B');c.rect(23,69,17,6,'W');c.rect(40,69,17,6,'W')
    c.outline();return c

CONTEXT={
 'indoor':(frame_indoor,'A basketball court is enclosed within a roofed sports hall.'),
 'indoors':(frame_indoors,'A person moves from outside into the sheltered interior of a house.'),
 'convenient':(frame_convenient,'An everyday shop is only a short walk from home.'),
 'familiar':(frame_familiar,'A person follows a well-known path toward their recognisable home.'),
 'common':(frame_common,'Repeated ordinary round buttons contrast with one unusual star-shaped button.'),
 'formal':(frame_formal,'A person wears a formal suit, crisp shirt and tie.'),
 'informal':(frame_informal,'A person wears a casual hoodie, jeans and sneakers.'),
}
