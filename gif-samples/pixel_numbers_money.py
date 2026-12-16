"""Individually drawn money and payment objects. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_cash(f,n):
    c=Canvas();t=f/n
    # Physical banknotes and loose coins illustrate cash rather than electronic money.
    poly(c,[(9,23),(59,12),(69,40),(19,51)],'g');poly(c,[(8,30),(64,22),(72,51),(16,59)],'G');poly(c,[(13,34),(60,27),(66,47),(20,54)],'L');poly(c,[(35,35),(47,33),(51,45),(39,47)],'G');c.rect(23,39,7,3,'g');c.rect(53,34,6,3,'g');d=round(3*sin(t*2*pi))
    for x,y,r in ((19,63,9),(43,62,11),(64,65+d,8)):
        poly(c,[(x+round(r*cos(a*pi/16)),y+round(r*.65*sin(a*pi/16))) for a in range(32)],'O');poly(c,[(x+round((r-2)*cos(a*pi/16)),y-2+round((r-2)*.55*sin(a*pi/16))) for a in range(32)],'Y');c.rect(x-1,y-4,3,4,'L')
    c.outline();return c


def frame_coin(f,n):
    c=Canvas();t=f/n
    # A single metallic coin turns to reveal its circular face and edge.
    w=6+round(22*abs(cos(t*pi)));cx=40;cy=40;poly(c,[(cx+round(w*cos(a*pi/32)),cy+round(29*sin(a*pi/32))) for a in range(64)],'O');poly(c,[(cx+round(max(2,w-4)*cos(a*pi/32)),cy-2+round(24*sin(a*pi/32))) for a in range(64)],'Y')
    if w>16:digit(c,35,29,1,'H',4);line(c,[(24,47),(28,54),(35,57)],'L',3)
    else:
        for y in range(21,62,5):c.rect(cx-2,y,4,2,'y')
    c.outline();return c


def frame_wallet(f,n):
    c=Canvas();t=f/n
    # An open folding wallet contains banknotes and payment cards in separate compartments.
    poly(c,[(8,29),(37,23),(72,29),(72,69),(40,74),(8,69)],'H');poly(c,[(12,33),(37,28),(40,70),(12,65)],'T');poly(c,[(40,33),(68,33),(68,65),(40,70)],'T');c.rect(46,27,19,23,'B');c.rect(49,31,6,5,'Y');c.rect(43,47,25,8,'H');c.rect(43,58,25,7,'H');d=round(6*sin(t*pi));poly(c,[(16,12-d),(34,9-d),(37,42),(19,45)],'G');c.rect(22,17-d,8,7,'L');c.rect(13,44,25,19,'H');line(c,[(40,34),(40,69)],'L',2);c.outline();return c


def frame_cash_machine(f,n):
    c=Canvas();t=f/n
    # A bank machine dispenses a physical banknote beneath its screen and keypad.
    c.rect(12,5,56,69,'N');c.rect(17,10,46,25,'D');c.rect(21,14,38,17,'C');c.rect(25,19,23,3,'W');c.rect(26,25,14,2,'B');c.rect(19,39,25,17,'D')
    for i in range(12):c.rect(22+i%3*7,41+i//3*3,5,2,'W')
    c.rect(50,39,12,5,'K');c.rect(52,37,8,3,'G');c.rect(22,59,36,6,'K');d=round(12*min(1,t*1.35));c.rect(28,62,24,d,'G');
    if d>5:c.rect(34,65,11,min(5,d-3),'L')
    c.outline();return c


def frame_currency(f,n):
    c=Canvas();t=f/n
    # Three independently drawn currency symbols represent different monetary systems.
    for x,col in ((17,'G'),(40,'B'),(63,'Y')):
        poly(c,[(x+round(11*cos(a*pi/16)),40+round(18*sin(a*pi/16))) for a in range(32)],col)
    line(c,[(20,28),(13,28),(11,34),(20,39),(22,45),(18,51),(11,51)],'W',3);line(c,[(17,24),(17,55)],'W',2)
    line(c,[(46,28),(38,27),(34,32),(34,47),(39,53),(46,51)],'W',3);c.rect(31,36,12,2,'W');c.rect(31,42,12,2,'W');line(c,[(68,28),(61,28),(58,34),(59,47),(56,52),(70,52)],'D',3);c.rect(55,39,12,3,'D');i=min(2,int(t*3));c.rect(7+i*23,64,20,4,'O');c.outline();return c


def frame_euro(f,n):
    c=Canvas();t=f/n
    # A euro symbol is engraved into a bimetallic representative coin.
    for r,col in ((32,'O'),(29,'Y'),(22,'N')):poly(c,[(40+round(r*cos(a*pi/40)),40+round(r*sin(a*pi/40))) for a in range(80)],col)
    line(c,[(52,24),(43,20),(31,25),(27,34),(27,46),(32,55),(43,60),(53,55)],'D',5);c.rect(20,33,27,4,'D');c.rect(20,43,27,4,'D');a=t*2*pi;x=40+round(27*cos(a));y=40+round(27*sin(a));c.rect(x-2,y-2,5,5,'W');c.outline();return c


def frame_dollar(f,n):
    c=Canvas();t=f/n
    # A green banknote carries a large dollar symbol.
    c.rect(5,18,70,44,'g');c.rect(9,22,62,36,'G');c.rect(12,25,56,30,'L');c.rect(15,28,50,24,'G');line(c,[(47,27),(34,27),(30,33),(35,38),(46,41),(50,47),(44,53),(31,53)],'W',4);line(c,[(40,23),(40,57)],'W',2);d=round(3*sin(t*2*pi));c.rect(18+d,32,5,5,'Y');c.rect(57-d,44,5,5,'Y');c.outline();return c


def frame_pound(f,n):
    c=Canvas();t=f/n
    # A representative British pound coin carries the sterling symbol.
    pts=[]
    for i in range(12):a=2*pi*i/12-pi/2;pts.append((40+round(32*cos(a)),40+round(32*sin(a))))
    poly(c,pts,'Y');poly(c,[(40+round(24*cos(a*pi/32)),40+round(24*sin(a*pi/32))) for a in range(64)],'N');line(c,[(52,24),(44,20),(34,23),(30,31),(33,46),(29,56),(53,56)],'D',5);c.rect(24,36,23,4,'D');d=round(4*sin(t*2*pi));line(c,[(16,26+d),(20,20+d)],'W',3);c.outline();return c

NUMBERS_MONEY={
 'cash':(frame_cash,'Physical banknotes and loose coins illustrate cash.'),
 'coin':(frame_coin,'A single metallic coin rotates to show its face and edge.'),
 'wallet':(frame_wallet,'An open folding wallet holds banknotes and payment cards.'),
 'cash machine':(frame_cash_machine,'A bank machine dispenses a banknote below its screen and keypad.'),
 'currency':(frame_currency,'Dollar, euro and sterling symbols illustrate distinct monetary systems.'),
 'euro':(frame_euro,'A large euro symbol appears on a representative bimetallic coin.'),
 'dollar':(frame_dollar,'A large dollar symbol appears on a stylized green banknote.'),
 'pound':(frame_pound,'A sterling symbol appears on a representative twelve-sided coin.'),
}
