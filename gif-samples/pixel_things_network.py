"""Individually drawn network and digital communication concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_internet(f,n):
    c=Canvas();t=f/n
    # A globe connects computers located in different parts of the world.
    x,y=40,37;r=26
    poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'B')
    poly(c,[(22,19),(31,14),(37,20),(35,28),(27,31),(30,40),(23,43),(16,34)],'G');poly(c,[(47,15),(61,20),(65,31),(55,37),(51,48),(43,53),(39,44),(44,35),(40,25)],'G');poly(c,[(27,44),(37,48),(36,57),(30,62)],'G')
    for i,(xx,yy) in enumerate(((7,8),(57,8),(7,60),(57,60))):
        line(c,[(xx+8,yy+7),(40,37)],'L',1);c.rect(xx,yy,16,12,'D');c.rect(xx+2,yy+2,12,8,'C');c.rect(xx-1,yy+12,18,3,'N')
        q=(t+i*.25)%1;px=round(xx+8+(40-xx-8)*q);py=round(yy+7+(37-yy-7)*q);c.rect(px-1,py-1,3,3,'Y')
    c.outline();return c


def frame_wifi(f,n):
    c=Canvas();t=f/n
    c.rect(8,50,64,19,'D');c.rect(11,53,58,12,'N');c.rect(13,57,15,4,'G');c.rect(33,57,4,4,'Y');c.rect(43,57,4,4,'G');c.rect(53,57,4,4,'G');line(c,[(14,50),(14,30)],'D',4);line(c,[(66,50),(66,30)],'D',4)
    for i,r in enumerate((12,22,32)):
        col='B' if int(t*6)%3>=i else 'N';line(c,[(40+round(r*cos(a*pi/32)),44-round(r*sin(a*pi/32))) for a in range(7,26)],col,5)
    c.rect(37,39,7,7,'B');c.outline();return c


def frame_network(f,n):
    c=Canvas();t=f/n
    nodes=[(40,39),(15,14),(65,14),(15,63),(65,63)]
    edges=[(0,1),(0,2),(0,3),(0,4),(1,2),(3,4)]
    for a,b in edges:line(c,[nodes[a],nodes[b]],'N',3)
    for i,(x,y) in enumerate(nodes):
        c.rect(x-8,y-7,16,13,'D');c.rect(x-5,y-4,10,7,'C' if i else 'Y');c.rect(x-10,y+6,20,3,'N')
    for i,(a,b) in enumerate(edges):
        q=(t+i/6)%1;x=round(nodes[a][0]+q*(nodes[b][0]-nodes[a][0]));y=round(nodes[a][1]+q*(nodes[b][1]-nodes[a][1]));c.rect(x-1,y-1,3,3,'G')
    c.outline();return c


def frame_signal(f,n):
    c=Canvas();t=f/n
    poly(c,[(30,72),(40,28),(50,72)],'N');line(c,[(32,63),(46,50),(35,49),(43,37)],'D',2);line(c,[(29,72),(51,72)],'D',3);c.rect(37,22,6,9,'R')
    for i,r in enumerate((12,22,32)):
        col='O' if int(t*6)%3>=i else 'N'
        for start,end in ((-pi/4,pi/4),(3*pi/4,5*pi/4)):
            line(c,[(40+round(r*cos(start+(end-start)*a/16)),26+round(r*sin(start+(end-start)*a/16))) for a in range(17)],col,3)
    c.outline();return c


def frame_website(f,n):
    c=Canvas();t=f/n
    c.rect(5,7,70,66,'D');c.rect(8,10,64,60,'W');c.rect(8,10,64,11,'N')
    for x,col in ((12,'R'),(18,'Y'),(24,'G')):c.rect(x,13,4,4,col)
    c.rect(33,12,34,6,'W');c.rect(12,25,56,8,'B');c.rect(12,37,23,22,'C');poly(c,[(13,57),(23,43),(34,57)],'G');c.rect(27,40,5,5,'Y')
    for i,w in enumerate((25,28,21,26)):c.rect(40,38+i*5,w,2,'N')
    c.rect(12,63,56,3,'B');d=round(3*sin(t*pi));poly(c,[(51+d,50),(51+d,66),(56+d,61),(61+d,65),(64+d,62),(59+d,57),(65+d,55)],'D');c.outline();return c


def frame_web(f,n):
    c=Canvas();t=f/n
    # Multiple interconnected browser pages illustrate the World Wide Web.
    for i,(x,y) in enumerate(((6,9),(43,9),(24,45))):
        c.rect(x,y,31,25,'D');c.rect(x+2,y+2,27,21,'W');c.rect(x+2,y+2,27,5,'B');c.rect(x+5,y+10,9,10,'C');c.rect(x+17,y+10,9,2,'N');c.rect(x+17,y+15,7,2,'N')
    paths=[[(37,21),(43,21)],[(21,34),(21,40),(39,40),(39,45)],[(58,34),(58,40),(43,40),(43,45)]]
    for i,pts in enumerate(paths):
        line(c,pts,'G',2);x,y=pts[min(len(pts)-1,int(((t+i/3)%1)*len(pts)))];c.rect(x-2,y-2,5,5,'Y')
    c.outline();return c


def frame_link(f,n):
    c=Canvas();t=f/n
    # Two web pages are joined by a recognizable chain-link symbol.
    for x,y in ((5,8),(48,46)):
        c.rect(x,y,27,26,'D');c.rect(x+2,y+2,23,22,'W');c.rect(x+2,y+2,23,5,'B');c.rect(x+5,y+11,17,2,'N');c.rect(x+5,y+16,12,2,'N')
    for cx,cy in ((30,31),(49,48)):
        pts=[]
        for i in range(33):
            a=i*pi/16;u=15*cos(a);v=7*sin(a);pts.append((cx+round((u-v)*.707),cy+round((u+v)*.707)))
        line(c,pts,'D',8);line(c,pts,'B',5)
    d=round(3*sin(t*pi));line(c,[(34+d,35+d),(45+d,45+d)],'Y',3);c.outline();return c


def frame_email(f,n):
    c=Canvas();t=f/n
    c.rect(6,9,68,61,'D');c.rect(9,12,62,54,'W');c.rect(9,12,62,8,'B');c.rect(14,24,52,4,'N');c.rect(14,31,36,3,'N')
    d=round(7*sin(t*pi));c.rect(22,40-d,38,25,'L');line(c,[(22,40-d),(41,54-d),(60,40-d)],'H',2);line(c,[(22,65-d),(35,51-d)],'T',2);line(c,[(60,65-d),(47,51-d)],'T',2);c.rect(55,23,10,8,'G');line(c,[(57,27),(60,29),(64,24)],'W',1);c.outline();return c

THINGS_NETWORK={
 'internet':(frame_internet,'Computers in different parts of the world exchange information through a global connection.'),
 'wi-fi':(frame_wifi,'A wireless router emits expanding wireless connection waves.'),
 'network':(frame_network,'Five computer nodes exchange information along multiple interconnected paths.'),
 'signal':(frame_signal,'A transmission tower emits repeated signal waves.'),
 'website':(frame_website,'A browser window displays a structured individual website.'),
 'web':(frame_web,'Multiple browser pages are connected to form the World Wide Web.'),
 'link':(frame_link,'A chain-link symbol joins two web pages, representing a hyperlink.'),
 'email':(frame_email,'An electronic envelope appears in a computer message window.'),
}
