"""Individually authored structural and spatial concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_structure(f,n):
    c=Canvas();t=f/n
    # A building's load-bearing framework is revealed before the walls are added.
    c.rect(6,68,68,5,'T');
    for x in (13,37,61):c.rect(x,22,6,46,'N')
    for y in (22,43,64):c.rect(13,y,54,5,'D')
    line(c,[(13,22),(40,7),(67,22)],'H',5);line(c,[(16,27),(37,43),(16,64)],'N',3);line(c,[(64,27),(43,43),(64,64)],'N',3)
    k=int(t*4)%4;x=19+(k%2)*24;y=27+(k//2)*21;c.rect(x,y,18,16,'C');c.outline();return c


def frame_base(f,n):
    c=Canvas();t=f/n
    # The wide bottom support of a tower is highlighted.
    c.rect(8,64,64,9,'Y');c.rect(15,57,50,7,'T');c.rect(25,41,30,16,'N');c.rect(29,25,22,16,'N');c.rect(34,9,12,16,'N');c.rect(25,41,30,3,'D');c.rect(29,25,22,3,'D');c.rect(34,9,12,3,'D');d=round(3*sin(t*2*pi));line(c,[(7,59+d),(7,55+d),(73,55+d),(73,59+d)],'O',2);c.outline();return c


def frame_basis(f,n):
    c=Canvas();t=f/n
    # Foundational facts support a conclusion, using a distinct conceptual building metaphor.
    for i,x in enumerate((7,30,53)):
        c.rect(x,52,20,20,'W');c.rect(x,52,20,5,('B','G','P')[i]);c.rect(x+4,61,12,2,'N');c.rect(x+4,66,9,2,'N');line(c,[(x+10,52),(x+10,44),(40,44)],'N',2)
    c.rect(14,32,52,9,'T');u=min(1,t*1.35);y=7+round(5*u);c.rect(20,y,40,20,'W');c.rect(25,y+5,30,4,'D');c.rect(25,y+12,24,2,'N');line(c,[(40,y+20),(40,32)],'O',3);c.outline();return c


def frame_layer(f,n):
    c=Canvas();t=f/n
    # A cross-section separates three differently coloured layers of material.
    d=round(7*sin(t*pi));
    for i,col in enumerate(('T','G','B')):
        y=49-i*(15+d);poly(c,[(7,y),(29,y-8),(73,y-8),(51,y),(51,y+12),(7,y+12)],col);poly(c,[(51,y),(73,y-8),(73,y+4),(51,y+12)],('H','g','b')[i]);line(c,[(7,y),(51,y),(73,y-8)],'W',1)
    c.outline();return c


def frame_surface(f,n):
    c=Canvas();t=f/n
    # The exposed top surface of a solid block is distinguished from its sides.
    poly(c,[(8,30),(38,11),(72,29),(43,48)],'Y');poly(c,[(8,30),(43,48),(43,72),(8,54)],'T');poly(c,[(43,48),(72,29),(72,53),(43,72)],'H');u=min(1,t*1.35);x=22+round(29*u);y=28+round(9*u);poly(c,[(x-6,y),(x,y-4),(x+6,y),(x,y+4)],'W');line(c,[(13,29),(40,15),(67,29),(43,43),(13,29)],'O',2);c.outline();return c


def frame_gap(f,n):
    c=Canvas();t=f/n
    # The empty space between two solid objects increases.
    d=round(7*sin(t*pi));c.rect(9-d,19,24,44,'B');c.rect(47+d,19,24,44,'G');c.rect(9-d,19,24,5,'b');c.rect(47+d,19,24,5,'g');x1=34-d;x2=46+d;line(c,[(x1,40),(x2,40)],'O',2);poly(c,[(x1,40),(x1+5,35),(x1+5,45)],'O');poly(c,[(x2,40),(x2-5,35),(x2-5,45)],'O');c.outline();return c


def frame_position(f,n):
    c=Canvas();t=f/n
    # A marker moves across a reference grid and identifies its current position.
    c.rect(7,7,66,66,'L');
    for i in range(1,6):line(c,[(7+i*11,7),(7+i*11,73)],'N',1);line(c,[(7,7+i*11),(73,7+i*11)],'N',1)
    pts=[(23,56),(34,45),(45,34),(56,23)];k=min(3,int(t*4));x,y=pts[k];line(c,[(7,y),(x,y),(x,73)],'B',2);poly(c,[(x-5,y-7),(x+5,y-7),(x+5,y+2),(x,y+10),(x-5,y+2)],'R');c.rect(x-2,y-4,5,5,'W');c.outline();return c


def frame_pattern(f,n):
    c=Canvas();t=f/n
    # A repeating geometric sequence continues by adding its next elements.
    c.rect(6,8,68,64,'W');count=5+min(4,int(t*5));
    for i in range(count):
        x=17+(i%3)*23;y=19+(i//3)*21
        if i%3==0:poly(c,[(x,y-7),(x+8,y+7),(x-8,y+7)],'R')
        elif i%3==1:c.rect(x-7,y-7,15,15,'B')
        else:poly(c,[(x+round(7*cos(a*pi/12)),y+round(7*sin(a*pi/12))) for a in range(24)],'G')
    c.outline();return c

IDEAS_STRUCTURE={
 'structure':(frame_structure,'A building framework reveals the arrangement of its supporting parts.'),
 'base':(frame_base,'The bottom support of a tower is highlighted.'),
 'basis':(frame_basis,'Foundational facts support a conclusion in a conceptual diagram.'),
 'layer':(frame_layer,'Three different layers of material are separated to reveal their arrangement.'),
 'surface':(frame_surface,'The exposed upper surface of a block is highlighted.'),
 'gap':(frame_gap,'The empty space between two solid objects increases.'),
 'position':(frame_position,'A marker identifies its current location on a reference grid.'),
 'pattern':(frame_pattern,'A repeating sequence of shapes continues across a grid.'),
}
