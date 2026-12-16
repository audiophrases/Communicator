"""Individually drawn digital actions and equipment. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_download(f,n):
    c=Canvas();t=f/n
    c.rect(6,39,68,31,'D');c.rect(10,43,60,23,'N');c.rect(15,48,50,5,'K');c.rect(57,59,5,3,'G')
    d=round(20*min(1,t*1.5));c.rect(34,5+d,12,17,'B');poly(c,[(23,22+d),(57,22+d),(40,38+d)],'B');c.rect(37,7+d,4,13,'C')
    c.outline();return c


def frame_save(f,n):
    c=Canvas();t=f/n
    # A document is committed to persistent storage, shown by a disk and confirmation.
    poly(c,[(8,7),(53,7),(53,53),(8,53)],'N');c.rect(11,10,39,40,'W');c.rect(16,16,28,5,'B');c.rect(16,26,28,2,'N');c.rect(16,32,22,2,'N');c.rect(16,38,25,2,'N')
    d=round(5*(1-min(1,t*1.5)));poly(c,[(34,28+d),(65,28+d),(74,37+d),(74,74),(34,74)],'B');c.rect(40,29+d,23,14,'N');c.rect(54,30+d,5,11,'D');c.rect(40,52,28,18,'W');c.rect(44,55,20,3,'N');c.rect(44,62,20,3,'N')
    if t>.5:line(c,[(8,62),(15,69),(28,55)],'G',4)
    c.outline();return c


def frame_click(f,n):
    c=Canvas();t=f/n
    # A computer mouse visibly registers a left-button click.
    poly(c,[(20,24),(27,13),(37,9),(45,9),(55,13),(62,24),(65,48),(60,65),(48,74),(32,74),(20,65),(15,48)],'N');poly(c,[(20,24),(27,13),(38,10),(38,35),(18,35)],'B' if .25<t<.7 else 'W');poly(c,[(42,10),(55,13),(62,24),(64,35),(42,35)],'W');c.rect(37,18,6,12,'D');c.rect(39,20,2,6,'C');line(c,[(19,36),(62,36)],'D',2);line(c,[(40,9),(40,3),(58,3)],'D',3)
    if .25<t<.7:
        line(c,[(12,17),(5,12)],'O',3);line(c,[(9,26),(3,26)],'O',3);line(c,[(18,9),(15,3)],'O',3)
    c.outline();return c


def frame_attach(f,n):
    c=Canvas();t=f/n
    # A paperclip attaches a separate document to an outgoing electronic message.
    c.rect(5,24,46,43,'D');c.rect(8,27,40,37,'W');c.rect(8,27,40,7,'B');c.rect(13,40,28,3,'N');c.rect(13,47,20,2,'N')
    d=round(15*(1-min(1,t*1.6)));poly(c,[(39,22-d),(65,22-d),(74,31-d),(74,61-d),(39,61-d)],'L');poly(c,[(65,22-d),(65,31-d),(74,31-d)],'N');c.rect(44,35-d,22,3,'G');c.rect(44,43-d,17,2,'H');c.rect(44,49-d,20,2,'H')
    line(c,[(45,30-d),(45,19-d),(49,15-d),(54,19-d),(54,32-d),(50,36-d),(48,33-d),(48,23-d)],'D',2);c.outline();return c


def frame_print(f,n):
    c=Canvas();t=f/n
    c.rect(19,5,42,28,'N');c.rect(22,8,36,25,'W');c.rect(6,27,68,30,'D');c.rect(9,30,62,23,'N');c.rect(54,34,11,5,'G');c.rect(13,44,54,9,'K')
    h=10+round(17*min(1,t*1.5));c.rect(19,48,42,h,'W');c.rect(24,52,30,3,'B')
    for i in range(3):
        y=58+i*5
        if y+2<48+h:c.rect(24,y,27-i*4,2,'N')
    c.outline();return c


def frame_printer(f,n):
    c=Canvas();t=f/n
    # The complete machine, including input tray, controls and output tray.
    poly(c,[(9,27),(18,14),(62,14),(71,27),(71,60),(9,60)],'N');c.rect(13,28,54,28,'W');c.rect(21,8,38,21,'W');c.rect(25,11,30,3,'N');c.rect(25,17,24,2,'N');c.rect(19,38,42,13,'D');c.rect(15,57,50,6,'D');poly(c,[(15,63),(65,63),(73,72),(7,72)],'N');c.rect(22,52,36,13,'L');c.rect(26,56,28,2,'N');c.rect(26,61,22,2,'N');c.rect(56,31,8,4,'G' if t<.5 else 'Y');c.outline();return c


def frame_scan(f,n):
    c=Canvas();t=f/n
    # A scanning beam travels over a sheet of paper on a flatbed scanner.
    poly(c,[(5,19),(59,19),(75,56),(21,56)],'D');poly(c,[(10,22),(56,22),(69,52),(24,52)],'C');poly(c,[(21,26),(49,26),(59,47),(31,47)],'W');line(c,[(28,31),(49,31)],'N',2);line(c,[(31,36),(52,36)],'N',2);line(c,[(34,41),(55,41)],'N',2)
    d=round(23*t);line(c,[(12+round(d*.43),24+d),(57+round(d*.43),24+d)],'G',3);poly(c,[(21,56),(75,56),(75,69),(21,69),(5,32),(5,19)],'N');c.rect(62,60,7,4,'G');c.outline();return c


def frame_update(f,n):
    c=Canvas();t=f/n
    # A software update installs progressively beneath a circular refresh symbol.
    c.rect(5,9,70,62,'D');c.rect(8,12,64,56,'W');c.rect(8,12,64,8,'B')
    pts=[(40+round(15*cos(-pi*.6+a*pi/24)),37+round(15*sin(-pi*.6+a*pi/24))) for a in range(42)];line(c,pts,'B',4);x,y=pts[-1];poly(c,[(x,y),(x-10,y-2),(x-4,y+8)],'B');c.rect(15,58,50,6,'N');c.rect(15,58,max(1,round(50*min(1,t*1.3))),6,'G');c.outline();return c

DIGITAL_ACTIONS={
 'download':(frame_download,'A blue downward arrow carries information into a receiving storage tray.'),
 'save':(frame_save,'A document is saved to persistent storage, represented by a disk and confirmation.'),
 'click':(frame_click,'A computer mouse visibly registers a left-button click.'),
 'attach':(frame_attach,'A separate document is added to an electronic message with a paperclip.'),
 'print':(frame_print,'Printed information gradually emerges on a physical sheet of paper.'),
 'printer':(frame_printer,'A complete printer displays its paper input, control panel and output tray.'),
 'scan':(frame_scan,'A moving scanning beam passes across a physical document on a flatbed scanner.'),
 'update':(frame_update,'A software installation progresses beneath a circular refresh symbol.'),
}
