"""Individually drawn payment and purchasing concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_cent(f,n):
    c=Canvas();t=f/n
    # A copper-coloured one-cent coin displays the small monetary denomination.
    for r,col in ((30,'o'),(27,'O'),(23,'T')):
        poly(c,[(40+round(r*cos(a*pi/32)),40+round(r*sin(a*pi/32))) for a in range(64)],col)
    digit(c,25,25,1,'H',5);line(c,[(54,39),(48,37),(43,42),(43,49),(48,54),(54,52)],'H',3);a=t*2*pi;x=40+round(27*cos(a));y=40+round(27*sin(a));c.rect(x-2,y-2,5,5,'L');c.outline();return c


def frame_penny(f,n):
    c=Canvas();t=f/n
    # A representative British copper penny bears a conventional 1p marking.
    for r,col in ((31,'H'),(28,'T'),(24,'O')):
        poly(c,[(40+round(r*cos(a*pi/32)),40+round(r*sin(a*pi/32))) for a in range(64)],col)
    digit(c,22,25,1,'H',5);line(c,[(44,59),(44,34),(55,34),(59,39),(59,46),(54,50),(44,50)],'H',4);d=round(4*sin(t*2*pi));line(c,[(17,29+d),(21,22+d)],'L',3);c.outline();return c


def frame_payment(f,n):
    c=Canvas();t=f/n
    # A payment card moves toward a card terminal, which confirms the transaction.
    c.rect(43,15,29,59,'D');c.rect(47,20,21,17,'C');c.rect(47,43,21,17,'N')
    for i in range(9):c.rect(49+i%3*6,45+i//3*5,4,3,'W')
    c.rect(49,62,7,5,'R');c.rect(59,62,7,5,'G');d=round(23*min(1,t*1.35));c.rect(6+d,37,29,20,'B');c.rect(10+d,41,7,5,'Y');c.rect(10+d,51,17,2,'W')
    if t>.7:line(c,[(51,28),(55,32),(64,23)],'G',3)
    c.outline();return c


def frame_credit(f,n):
    c=Canvas();t=f/n
    # A credit card enables a purchase now, with a bill payable at a later date.
    c.rect(7,11,45,29,'B');c.rect(7,11,45,6,'b');c.rect(12,21,10,8,'Y');c.rect(12,33,24,3,'W');c.rect(47,33,26,39,'W');c.rect(47,33,26,7,'R');digit(c,52,45,3,'D',2);digit(c,61,45,0,'D',2);c.rect(52,59,16,2,'N');c.rect(52,64,16,2,'N');d=round(3*sin(t*2*pi));poly(c,[(18+d,49),(34+d,49),(34+d,44),(43+d,54),(34+d,64),(34+d,59),(18+d,59)],'O');c.outline();return c


def frame_account(f,n):
    c=Canvas();t=f/n
    # A personal bank ledger shows deposits, withdrawals and a remaining balance.
    c.rect(8,6,64,68,'W');c.rect(8,6,64,13,'B');c.rect(13,9,10,7,'C');c.rect(27,10,36,3,'W')
    for i,(v,col) in enumerate(((5,'G'),(2,'R'),(3,'B'))):
        y=25+i*15;c.rect(13,y,26,3,'N');c.rect(13,y+6,19,2,'N');digit(c,51,y,v,col,2);digit(c,60,y,0,col,2)
        if i==0:c.rect(42,y+2,7,2,'G');c.rect(44,y,2,7,'G')
        if i==1:c.rect(42,y+2,7,2,'R')
    d=round(2*sin(t*2*pi));c.rect(12,55+d,56,2,'O');c.outline();return c


def frame_price(f,n):
    c=Canvas();t=f/n
    # A clothing item is accompanied by a swinging tag with a specified price.
    poly(c,[(8,22),(19,14),(30,19),(40,14),(51,22),(46,37),(40,32),(40,67),(19,67),(19,32),(13,37)],'G');line(c,[(20,15),(30,25),(40,15)],'W',2);d=round(3*sin(t*2*pi));line(c,[(41,29),(53+d,38)],'H',2);poly(c,[(53+d,38),(72+d,38),(72+d,68),(49+d,68),(49+d,44)],'Y');c.rect(54+d,42,3,3,'H');digit(c,53+d,51,2,'D',2);digit(c,62+d,51,0,'D',2);c.outline();return c


def frame_cost(f,n):
    c=Canvas();t=f/n
    # Coins leave a purse in exchange for an item, illustrating the cost paid.
    poly(c,[(8,39),(13,28),(35,28),(40,39),(38,67),(10,67)],'P');c.rect(13,25,22,6,'N');c.rect(21,22,5,5,'Y');c.rect(49,17,24,35,'T');poly(c,[(49,17),(61,10),(73,17),(61,24)],'L');c.rect(58,26,5,26,'H');u=min(1,t*1.35)
    for i in range(3):
        x=24+round(33*u)+i*4;y=30-round(18*sin(u*pi))+i*5;poly(c,[(x+round(4*cos(a*pi/12)),y+round(4*sin(a*pi/12))) for a in range(24)],'Y')
    c.outline();return c


def frame_receipt(f,n):
    c=Canvas();t=f/n
    # A printed purchase receipt emerges from a point-of-sale printer.
    c.rect(13,7,54,30,'D');c.rect(17,11,46,22,'N');c.rect(24,22,32,5,'K');h=15+round(29*min(1,t*1.35));c.rect(23,26,34,h,'W');c.rect(28,30,24,4,'B')
    for y in range(39,26+h-4,6):c.rect(28,y,12,2,'N');c.rect(47,y,5,2,'D')
    if h>35:
        for x in range(29,52,3):c.rect(x,26+h-8,1,6,'D')
    c.outline();return c

NUMBERS_PAYMENTS={
 'cent':(frame_cent,'A copper-coloured representative coin displays a one-cent marking.'),
 'penny':(frame_penny,'A representative British penny displays the 1p denomination.'),
 'payment':(frame_payment,'A card is presented to a payment terminal that confirms the transaction.'),
 'credit':(frame_credit,'A credit card is associated with a bill due at a later date.'),
 'account':(frame_account,'A bank ledger records deposits, withdrawals and a remaining balance.'),
 'price':(frame_price,'A garment has an attached tag showing its asking price.'),
 'cost':(frame_cost,'Coins leave a purse in exchange for a product.'),
 'receipt':(frame_receipt,'A point-of-sale printer produces an itemized purchase receipt.'),
}
