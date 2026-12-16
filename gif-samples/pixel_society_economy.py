"""Individually authored economic and institutional vocabulary scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_economy(f,n):
    c=Canvas();t=f/n
    # Production, commerce and household consumption form a circular economic system.
    c.rect(8,12,25,22,'N');poly(c,[(8,12),(16,6),(16,12),(25,6),(25,12),(33,12)],'D');c.rect(25,4,5,8,'H');c.rect(12,21,6,9,'C');c.rect(22,21,6,9,'C')
    c.rect(49,12,23,23,'T');c.rect(47,12,27,6,'R');c.rect(53,21,8,7,'W');c.rect(64,21,5,14,'H')
    c.rect(28,52,24,20,'G');poly(c,[(25,52),(40,41),(55,52)],'R');c.rect(37,60,8,12,'H');c.rect(31,56,5,5,'W')
    line(c,[(34,22),(46,22)],'O',2);poly(c,[(43,17),(49,22),(43,27)],'O');line(c,[(66,37),(66,50),(54,58)],'O',2);poly(c,[(55,52),(50,61),(60,61)],'O');line(c,[(27,59),(14,50),(14,36)],'O',2);poly(c,[(9,42),(14,35),(19,42)],'O')
    pts=[(35,22),(41,22),(47,22),(66,40),(66,49),(58,55),(24,57),(15,49),(14,40)];x,y=pts[min(8,int(t*9))];c.rect(x-2,y-2,5,5,'Y');c.outline();return c


def frame_economic(f,n):
    c=Canvas();t=f/n
    # Indicators compare economic production and employment across periods.
    c.rect(6,7,68,66,'W');c.rect(6,7,68,7,'B');line(c,[(12,20),(12,61),(68,61)],'D',2);u=min(1,t*1.35)
    for i,(h1,h2) in enumerate(((15,12),(23,18),(33,27))):
        x=17+i*17;a=round(h1*u);b=round(h2*u);c.rect(x,60-a,6,a,'B');c.rect(x+7,60-b,6,b,'G')
    c.rect(15,66,8,3,'B');c.rect(26,66,12,2,'N');c.rect(43,66,8,3,'G');c.rect(54,66,12,2,'N');c.outline();return c


def frame_financial(f,n):
    c=Canvas();t=f/n
    # Financial records show money moving between accounts.
    c.rect(7,8,43,65,'W');c.rect(7,8,43,8,'B');c.rect(13,22,31,3,'N');c.rect(13,30,18,3,'N');c.rect(35,29,9,5,'Y');c.rect(13,40,18,3,'N');c.rect(35,39,9,5,'Y');c.rect(13,50,18,3,'N');c.rect(35,49,9,5,'Y');c.rect(13,60,31,7,'G');c.rect(54,16,19,55,'D');c.rect(57,20,13,12,'C')
    for i in range(3):
        for j in range(3):c.rect(57+j*5,38+i*7,3,4,'Y' if (i*3+j)==int(t*9) else 'N')
    c.rect(57,61,13,5,'G');c.outline();return c


def frame_tax(f,n):
    c=Canvas();t=f/n
    # Part of a payment is transferred to a public treasury that funds shared services.
    c.rect(6,9,28,21,'G');c.rect(9,12,22,15,'W');c.rect(16,16,8,7,'G');poly(c,[(47,18),(59,7),(72,18)],'T');c.rect(48,18,23,5,'N');c.rect(50,23,4,16,'N');c.rect(57,23,4,16,'N');c.rect(64,23,4,16,'N');c.rect(46,39,27,5,'D');line(c,[(34,20),(46,20)],'O',2);poly(c,[(41,16),(47,20),(41,24)],'O')
    u=min(1,t*1.35);x=30+round(21*u);y=27+round(11*u);poly(c,[(x+round(5*cos(a*pi/12)),y+round(5*sin(a*pi/12))) for a in range(24)],'Y');c.rect(x-1,y-3,2,6,'T')
    c.rect(10,55,26,17,'B');poly(c,[(8,55),(23,45),(38,55)],'R');c.rect(20,62,7,10,'W');c.rect(48,52,24,20,'W');c.rect(57,55,6,14,'R');c.rect(53,59,14,6,'R');line(c,[(59,45),(59,49)],'N',2);line(c,[(49,45),(23,45)],'N',2);c.outline();return c


def frame_union(f,n):
    c=Canvas();t=f/n
    # Workers jointly raise a shared proposal at a negotiation table.
    for i,(x,col,skin) in enumerate(((15,'B','E'),(39,'G','S'),(64,'P','E'))):
        c.rect(x-6,29,13,14,skin);c.rect(x-6,29,13,4,'H');c.rect(x-9,43,19,22,col)
        d=round(3*sin(t*2*pi+i));line(c,[(x+7,47),(x+10,38),(x+9,25+d)],skin,3)
    c.rect(8,65,64,8,'T');c.rect(20,7,40,18,'W');c.rect(24,11,32,3,'B');c.rect(24,17,25,2,'N');c.rect(27,59,26,6,'W');c.outline();return c


def frame_state(f,n):
    c=Canvas();t=f/n
    # A territory contains public institutions and a shared administrative structure.
    poly(c,[(9,20),(23,8),(51,9),(70,20),(73,49),(61,69),(27,72),(8,52)],'L');poly(c,[(26,22),(40,12),(54,22)],'T');c.rect(27,22,26,5,'N');c.rect(30,27,4,14,'N');c.rect(38,27,4,14,'N');c.rect(46,27,4,14,'N');c.rect(25,41,30,4,'D');c.rect(12,53,18,12,'B');poly(c,[(10,53),(21,45),(32,53)],'R');c.rect(50,51,17,14,'W');c.rect(56,53,5,10,'R');c.rect(53,56,11,4,'R');k=int(t*4)%2;line(c,[(40,45),(40,49),(21 if k==0 else 59,49)],'O',3);c.outline();return c


def frame_public(f,n):
    c=Canvas();t=f/n
    # A public park is open to people arriving from different directions.
    c.rect(6,9,68,64,'G');c.rect(31,9,18,64,'L');c.rect(6,35,68,13,'L');c.rect(10,13,15,12,'g');c.rect(16,25,3,7,'H');c.rect(54,13,15,12,'g');c.rect(60,25,3,7,'H');c.rect(11,54,15,4,'T');c.rect(12,58,3,7,'H');c.rect(22,58,3,7,'H')
    d=round(8*sin(t*pi));
    for x,y,col,skin in ((14+d,36,'B','E'),(59-d,35,'P','S'),(39,51-d,'R','E')):
        c.rect(x-4,y-8,9,8,skin);c.rect(x-5,y,11,9,col);c.rect(x-4,y+9,3,5,'D');c.rect(x+2,y+9,3,5,'D')
    c.outline();return c


def frame_power(f,n):
    c=Canvas();t=f/n
    # A person in a decision-making position can direct several institutional actions.
    c.rect(29,8,22,22,'E');c.rect(29,8,22,6,'h');c.rect(25,30,30,15,'D');c.rect(10,45,60,6,'T');c.rect(15,55,12,14,'B');c.rect(34,55,12,14,'G');c.rect(53,55,12,14,'P');k=min(2,int(t*3));x=21+k*19;line(c,[(52,35),(60,38),(x,53)],'E',4);c.rect(x-3,58,6,6,'Y');c.outline();return c

SOCIETY_ECONOMY={
 'economy':(frame_economy,'Production, trade and household consumption form a connected economic system.'),
 'economic':(frame_economic,'Comparative indicators illustrate economic activity.'),
 'financial':(frame_financial,'Financial accounts and a calculator represent monetary records.'),
 'tax':(frame_tax,'Part of a payment contributes to public revenue and shared services.'),
 'union':(frame_union,'Workers collectively present a shared proposal in a trade-union context.'),
 'state':(frame_state,'A territory contains a common administration and public institutions.'),
 'public':(frame_public,'A shared park is accessible to people arriving from several directions.'),
 'power':(frame_power,'A person exercises decision-making authority over several actions.'),
}
