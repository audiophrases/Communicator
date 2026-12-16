"""Individually drawn paper objects and physical documents. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_paper(f,n):
    c=Canvas();t=f/n
    c.rect(12,18,46,55,'N');c.rect(15,15,46,55,'W');c.rect(18,12,46,55,'N');d=round(4*sin(t*pi));poly(c,[(21,7),(61,7),(61,53),(51,63+d),(21,63)],'W');poly(c,[(51,63+d),(51,53),(61,53)],'L');line(c,[(24,10),(58,10)],'N',1);c.outline();return c


def frame_pen(f,n):
    c=Canvas();t=f/n
    c.rect(8,48,64,25,'L');line(c,[(11,56),(26,56)],'N',1);line(c,[(11,65),(66,65)],'N',1)
    d=round(5*sin(t*pi));poly(c,[(24+d,58),(29+d,44),(58+d,9),(68+d,17),(39+d,51)],'B');poly(c,[(24+d,58),(29+d,44),(39+d,51)],'N');poly(c,[(24+d,58),(27+d,50),(32+d,54)],'D');line(c,[(35+d,42),(57+d,15)],'C',3);poly(c,[(58+d,9),(61+d,5),(71+d,13),(68+d,17)],'D');line(c,[(61+d,19),(53+d,29)],'N',3);line(c,[(17,59),(24+d,58)],'B',2);c.outline();return c


def frame_document(f,n):
    c=Canvas();t=f/n
    poly(c,[(12,5),(54,5),(68,19),(68,74),(12,74)],'N');poly(c,[(15,8),(52,8),(65,21),(65,71),(15,71)],'W');poly(c,[(52,8),(52,21),(65,21)],'L');c.rect(21,17,25,5,'B')
    for i,w in enumerate((35,38,28,37,32,24)):c.rect(21,27+i*5,w,2,'D')
    line(c,[(21,64),(35,64)],'N',1);line(c,[(22,61),(27,56),(29,63),(35,58)],'B',2)
    d=round(2*sin(t*2*pi));poly(c,[(51,55+d),(56,57+d),(59,62+d),(56,67+d),(50,69+d),(45,64+d),(46,58+d)],'R');c.rect(50,60+d,4,4,'Y');c.outline();return c


def frame_form(f,n):
    c=Canvas();t=f/n
    c.rect(8,8,64,66,'N');c.rect(11,11,58,60,'W');c.rect(17,16,31,5,'B')
    for i in range(3):
        y=25+i*10;c.rect(17,y,14,2,'D');c.rect(34,y-2,28,6,'L');c.rect(34,y+3,28,1,'N')
        if t>=i*.22:c.rect(37,y,19-i*3,2,'B')
    for x in (18,44):c.rect(x,57,9,9,'N');c.rect(x+2,59,5,5,'W');c.rect(x+12,61,9,2,'D')
    if t>.5:line(c,[(19,61),(22,64),(28,56)],'G',2)
    c.outline();return c


def frame_passport(f,n):
    c=Canvas();t=f/n
    # A passport opens to show a portrait, personal-data lines and travel stamp.
    c.rect(5,12,70,56,'b');c.rect(8,15,64,50,'L');c.rect(38,15,4,50,'N');c.rect(12,20,20,23,'W');c.rect(17,23,10,10,'S');c.rect(17,23,10,3,'H');c.rect(15,33,14,8,'B')
    for y in (47,52,57):c.rect(12,y,21,2,'D')
    c.rect(46,21,22,3,'B');c.rect(46,28,19,2,'N');c.rect(46,33,19,2,'N');d=round(2*sin(t*pi));line(c,[(48,43+d),(63,43+d),(66,55+d),(49,55+d),(48,43+d)],'R',2);line(c,[(51,48+d),(63,51+d)],'R',1)
    c.outline();return c


def frame_card(f,n):
    c=Canvas();t=f/n
    # A wallet-sized payment or identification card has a chip and printed details.
    poly(c,[(7,19),(12,14),(68,14),(73,19),(73,61),(68,66),(12,66),(7,61)],'B');c.rect(10,18,60,8,'b');c.rect(15,31,18,14,'Y');line(c,[(20,31),(20,45)],'y',1);line(c,[(27,31),(27,45)],'y',1);line(c,[(15,38),(33,38)],'y',1)
    for x in (15,28,41,54):c.rect(x,51,9,3,'W')
    d=round(3*sin(t*pi));line(c,[(51+d,31),(58+d,28),(63+d,31)],'C',2);line(c,[(54+d,35),(58+d,33),(61+d,35)],'C',2);c.rect(57+d,38,3,3,'W');c.outline();return c


def frame_label(f,n):
    c=Canvas();t=f/n
    # A hanging product tag carries printed identifying information.
    c.rect(9,8,35,53,'T');c.rect(12,11,29,47,'L');c.rect(22,8,10,53,'H');d=round(3*sin(t*2*pi));line(c,[(27,16),(49,12),(55+d,24)],'D',2)
    poly(c,[(43+d,23),(59+d,19),(72+d,29),(72+d,65),(43+d,65)],'Y');c.rect(53+d,25,5,5,'D');c.rect(47+d,35,21,3,'H');c.rect(47+d,42,16,2,'H')
    for x in (48,51,55,57,62,65):c.rect(x+d,49,1 if x%2 else 2,10,'D')
    c.outline();return c


def frame_ticket(f,n):
    c=Canvas();t=f/n
    # A perforated admission ticket has a small detachable stub and barcode.
    poly(c,[(5,20),(75,20),(75,34),(69,34),(69,44),(75,44),(75,60),(5,60),(5,44),(11,44),(11,34),(5,34)],'T');c.rect(13,23,43,34,'L');c.rect(17,27,34,6,'B');c.rect(17,38,27,2,'H');c.rect(17,43,34,2,'H');c.rect(17,49,20,3,'R')
    for y in range(24,58,5):c.rect(58,y,2,3,'H')
    for x in (63,66,68,71):c.rect(x,24,1,7,'D')
    d=round(2*sin(t*2*pi));line(c,[(60,62+d),(73,62+d)],'O',2);c.outline();return c

THINGS_DOCUMENTS={
 'paper':(frame_paper,'A small stack of blank paper sheets shows a slightly curling corner.'),
 'pen':(frame_pen,'A ballpoint pen writes a short blue line on paper.'),
 'document':(frame_document,'An official-looking printed document has structured text, signature and seal.'),
 'form':(frame_form,'A printed form contains fields and selection boxes that are gradually completed.'),
 'passport':(frame_passport,'An open passport contains an identity portrait, data lines and travel stamp.'),
 'card':(frame_card,'A wallet-sized card has a chip, printed details and a contactless symbol.'),
 'label':(frame_label,'A printed identification tag hangs from a product.'),
 'ticket':(frame_ticket,'A perforated admission ticket has printed information and a detachable stub.'),
}
