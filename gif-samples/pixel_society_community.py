"""Individually authored community and social support scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_community(f,n):
    c=Canvas();t=f/n
    # Neighbours from several homes tend a shared garden.
    for x,col in ((8,'B'),(32,'P'),(56,'G')):
        c.rect(x,15,16,19,col);poly(c,[(x-2,15),(x+8,6),(x+18,15)],'R');c.rect(x+6,25,5,9,'H')
    c.rect(8,62,64,11,'T')
    for i,(x,col,skin) in enumerate(((18,'G','E'),(40,'B','S'),(62,'P','E'))):
        c.rect(x-5,39,11,11,skin);c.rect(x-5,39,11,3,'H');c.rect(x-7,50,15,12,col);d=round(3*sin(t*2*pi+i));line(c,[(x+6,53),(x+10,58+d)],skin,3);line(c,[(x,67),(x,58)],'g',2);line(c,[(x-5,59),(x,62),(x+5,57)],'G',3)
    c.outline();return c


def frame_society(f,n):
    c=Canvas();t=f/n
    # Education, healthcare, transport and households form interconnected parts of society.
    c.rect(5,6,32,28,'L');c.rect(43,6,32,28,'L');c.rect(5,43,32,30,'L');c.rect(43,43,32,30,'L')
    c.rect(11,17,21,14,'B');poly(c,[(9,17),(21,9),(34,17)],'T');c.rect(18,23,7,8,'W');c.rect(49,12,20,19,'W');c.rect(57,15,5,13,'R');c.rect(53,19,13,5,'R');c.rect(9,53,24,12,'Y');c.rect(12,56,6,4,'C');c.rect(21,56,9,4,'C');c.rect(12,64,5,5,'K');c.rect(25,64,5,5,'K');c.rect(48,55,22,14,'G');poly(c,[(46,55),(59,45),(72,55)],'R');c.rect(56,60,7,9,'H')
    k=int(t*4)%4
    for i,(a,b) in enumerate((((37,21),(43,21)),((59,34),(59,43)),((37,58),(43,58)),((21,34),(21,43)))):line(c,[a,b],'O' if k==i else 'N',3)
    c.outline();return c


def frame_social(f,n):
    c=Canvas();t=f/n
    # Friends interact around a cafe table, taking turns speaking.
    for i,(x,y,col,skin) in enumerate(((15,23,'B','E'),(40,10,'P','S'),(65,23,'G','E'))):
        c.rect(x-6,y,13,14,skin);c.rect(x-6,y,13,4,'H');c.rect(x-9,y+14,19,20,col)
    c.rect(8,54,64,8,'T');c.rect(15,62,5,11,'H');c.rect(61,62,5,11,'H')
    for x in (22,40,58):c.rect(x-4,47,8,7,'W');c.rect(x+4,48,3,4,'N')
    k=min(2,int(t*3));x=(7,29,53)[k];y=(6,32,6)[k];c.rect(x,y,21,10,'W');c.rect(x+4,y+4,13,2,'N');poly(c,[(x+8,y+10),(x+14,y+10),(x+11,y+15)],'W');c.outline();return c


def frame_population(f,n):
    c=Canvas();t=f/n
    # A geographical area contains a countable collection of people.
    poly(c,[(8,20),(22,7),(54,8),(72,24),(70,57),(53,72),(20,69),(7,49)],'L');u=min(1,t*1.35);count=6+round(6*u)
    for i in range(count):
        x=17+(i%4)*15;y=15+(i//4)*19;skin='E' if i%2 else 'S';col=('B','G','P','R')[i%4];c.rect(x-3,y,7,7,skin);c.rect(x-4,y+7,9,9,col)
    c.outline();return c


def frame_charity(f,n):
    c=Canvas();t=f/n
    # Volunteers sort food donations at a community aid centre.
    c.rect(5,6,70,68,'L');c.rect(8,9,64,12,'G');poly(c,[(40,19),(31,12),(34,8),(40,11),(46,8),(49,12)],'W')
    for x,skin,col in ((19,'E','B'),(59,'S','P')):c.rect(x-7,28,15,16,skin);c.rect(x-7,28,15,5,'H');c.rect(x-10,44,21,18,col)
    c.rect(8,61,64,12,'T');c.rect(28,53,25,16,'H');c.rect(30,53,21,5,'L');d=round(6*sin(t*pi));c.rect(35,39+d,10,14,'Y');c.rect(35,39+d,10,4,'W');line(c,[(27,48),(36,44+d)],'E',4);line(c,[(49,48),(44,46+d)],'S',4);c.outline();return c


def frame_donate(f,n):
    c=Canvas();t=f/n
    # A hand places a coin in a donation box marked with a heart.
    c.rect(13,42,54,31,'B');c.rect(13,42,54,7,'b');c.rect(27,44,26,3,'K');poly(c,[(40,67),(29,58),(29,54),(34,51),(40,55),(46,51),(51,54),(51,58)],'M');u=min(1,t*1.35);y=10+round(32*u)
    poly(c,[(40+round(7*cos(a*pi/12)),y+round(7*sin(a*pi/12))) for a in range(24)],'Y');c.rect(39,y-4,2,8,'T');poly(c,[(14,y-6),(14,y-15 if y>19 else 4),(29,y-8),(38,y-4),(37,y),(28,y-1),(21,y+2)],'S')
    c.rect(13,49,54,2,'b');c.outline();return c


def frame_poverty(f,n):
    c=Canvas();t=f/n
    # An empty household food shelf and a nearly empty wallet show material hardship.
    c.rect(6,7,68,66,'L');c.rect(9,10,33,57,'H');c.rect(13,14,25,48,'W');c.rect(13,29,25,4,'T');c.rect(13,47,25,4,'T');c.rect(17,19,8,10,'N');c.rect(17,17,8,3,'D');c.rect(46,27,24,31,'T');c.rect(49,30,18,19,'H');d=round(4*sin(t*2*pi));c.rect(54,44+d,8,7,'Y');c.rect(46,48,24,10,'T');c.rect(49,52,18,3,'H');c.outline();return c


def frame_organisation(f,n):
    c=Canvas();t=f/n
    # People in distinct roles are connected by an organisational chart.
    nodes=[(40,7,'B'),(18,31,'G'),(62,31,'P'),(10,55,'G'),(30,55,'G'),(50,55,'P'),(70,55,'P')];edges=[(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)];k=min(5,int(t*6))
    for i,(a,b) in enumerate(edges):
        x,y,_=nodes[a];xx,yy,_=nodes[b];line(c,[(x,y+15),(x,y+20),(xx,y+20),(xx,yy)],'O' if i==k else 'N',2)
    for x,y,col in nodes:c.rect(x-7,y,15,18,'W');c.rect(x-3,y+2,7,7,'E');c.rect(x-5,y+9,11,7,col)
    c.outline();return c

SOCIETY_COMMUNITY={
 'community':(frame_community,'Neighbours from several households tend a shared garden.'),
 'society':(frame_society,'Several interconnected civic institutions represent parts of society.'),
 'social':(frame_social,'Friends take turns speaking during a shared social activity.'),
 'population':(frame_population,'A collection of people inhabits a geographical area.'),
 'charity':(frame_charity,'Volunteers sort donated food at a community aid centre.'),
 'donate':(frame_donate,'A person places a coin in a charitable donation box.'),
 'poverty':(frame_poverty,'An almost empty cupboard and wallet represent material deprivation.'),
 'organisation':(frame_organisation,'An organisational chart connects people in coordinated roles.'),
}
