"""Individually drawn printed learning materials. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_dictionary(f,n):
    c=Canvas();t=f/n
    # An alphabetical reference book, with an indexed entry brought into focus.
    c.rect(8,8,64,65,'B');c.rect(12,11,56,59,'W');c.rect(38,11,4,59,'N')
    # Pixel letters A and B establish alphabetical organization.
    line(c,[(18,25),(23,15),(28,25)],'B',2);line(c,[(20,21),(26,21)],'B',2)
    line(c,[(48,25),(48,15),(56,15),(59,18),(56,20),(48,20),(56,20),(59,23),(56,25),(48,25)],'B',2)
    for x in (17,46):
        for y in range(31,63,10):c.rect(x,y,9,3,'D');c.rect(x,y+5,18,2,'N')
    y=29+int(t*4)*10;c.rect(15,y,22,10,'Y');c.rect(17,y+2,9,3,'D');c.rect(17,y+7,17,2,'D')
    for i,col in enumerate(('R','G','P')):c.rect(68,18+i*14,7,9,col)
    c.outline();return c


def frame_diary(f,n):
    c=Canvas();t=f/n
    # A dated personal journal is filled with a daily entry.
    c.rect(8,5,64,70,'P');c.rect(12,9,56,62,'W');c.rect(12,9,5,62,'p')
    c.rect(22,15,28,12,'C');c.rect(25,11,4,7,'D');c.rect(43,11,4,7,'D')
    # Small calendar date numeral.
    line(c,[(30,18),(37,18),(37,22),(30,22),(30,25),(37,25)],'D',1)
    for i in range(6):
        y=33+i*5
        if i<=int(t*7):c.rect(22,y,35-(i%3)*5,2,'D')
    x=39+round(12*sin(t*4*pi));y=34+round(25*t)
    line(c,[(x,y),(x+12,y-17)],'Y',4);c.rect(x-1,y,3,3,'K')
    c.rect(60,12,5,58,'R');poly(c,[(60,69),(65,69),(65,77),(62,74),(60,77)],'R')
    c.outline();return c


def frame_worksheet(f,n):
    c=Canvas();t=f/n
    # A pupil's exercise sheet contains numbered questions and answer boxes.
    c.rect(8,5,56,70,'N');c.rect(11,7,50,65,'W');c.rect(16,12,40,6,'B')
    for i in range(4):
        y=24+i*11;c.rect(17,y,5,5,'C');c.rect(26,y,19,2,'D');c.rect(26,y+4,11,2,'N');c.rect(49,y-1,8,8,'N');c.rect(51,y+1,4,4,'W')
        if i<=int(t*4):line(c,[(49,y+3),(52,y+6),(58,y-2)],'G',2)
    d=round(4*sin(t*2*pi));line(c,[(61,59+d),(73,40+d)],'Y',5);poly(c,[(58,65+d),(59,57+d),(65,61+d)],'T');c.rect(58,63+d,3,3,'K')
    c.outline();return c


def frame_page(f,n):
    c=Canvas();t=f/n
    # One physical page turns over in an open book.
    poly(c,[(5,15),(37,20),(75,15),(75,66),(40,74),(5,66)],'W');line(c,[(40,20),(40,74)],'N',2)
    for y in range(25,62,7):c.rect(11,y,22,2,'N');c.rect(47,y,22,2,'N')
    d=round(30*min(1,t*1.7));poly(c,[(40,20),(73-d,10),(73-d,61),(40,74)],'L');line(c,[(73-d,10),(73-d,61)],'O',2)
    for y in (28,36,44,52):line(c,[(43,y),(max(43,69-d),y-4)],'N',1)
    c.outline();return c


def frame_paragraph(f,n):
    c=Canvas();t=f/n
    # One complete paragraph is highlighted among other blocks of text.
    c.rect(9,4,62,72,'N');c.rect(12,7,56,66,'W')
    for y,w in ((12,38),(17,43),(22,29),(31,38),(36,43),(41,43),(46,24),(55,37),(60,43),(65,22)):
        x=22 if y in (12,31,55) else 17;c.rect(x,y,w,2,'D')
    d=round(2*sin(t*2*pi));line(c,[(14-d,29),(64+d,29),(64+d,50),(14-d,50),(14-d,29)],'O',2)
    c.outline();return c


def frame_sentence(f,n):
    c=Canvas();t=f/n
    # A complete sentence starts with a capital and ends with punctuation.
    c.rect(5,15,70,50,'W');c.rect(5,15,70,4,'B')
    # Letter I, word groups, and a final full stop on a common baseline.
    c.rect(12,29,9,3,'D');c.rect(15,29,3,16,'D');c.rect(12,43,9,3,'D');c.rect(26,35,17,11,'D');c.rect(48,35,16,11,'D');c.rect(68,42,4,4,'D')
    for x in (29,35,52,58):c.rect(x,38,2,5,'W')
    x=12+round(60*min(1,t*1.7));line(c,[(12,52),(x,52)],'O',3)
    c.outline();return c


def frame_title(f,n):
    c=Canvas();t=f/n
    # A prominent heading is identified above the smaller body text.
    c.rect(9,5,62,70,'N');c.rect(12,8,56,64,'W');c.rect(20,18,40,7,'B');c.rect(26,28,28,3,'b')
    c.rect(17,37,46,22,'C');poly(c,[(17,59),(29,44),(40,53),(51,40),(63,56),(63,59)],'G');c.rect(53,40,5,5,'Y');c.rect(17,63,42,2,'D');c.rect(17,67,30,2,'D')
    d=round(2*sin(t*2*pi));line(c,[(16-d,14),(64+d,14),(64+d,33),(16-d,33),(16-d,14)],'O',2)
    c.outline();return c


def frame_chapter(f,n):
    c=Canvas();t=f/n
    # A new numbered chapter begins in a book after the preceding section.
    poly(c,[(5,11),(39,16),(75,11),(75,68),(39,74),(5,68)],'W');line(c,[(39,16),(39,74)],'N',2)
    for y in range(21,62,6):c.rect(11,y,22,2,'N')
    c.rect(45,19,23,20,'B');line(c,[(51,24),(62,24),(62,29),(51,29),(51,34),(62,34)],'W',3)
    for y in range(44,63,6):c.rect(45,y,23,2,'D')
    d=round(3*sin(t*2*pi));poly(c,[(48,9+d),(62,9+d),(62,17+d),(55,13+d),(48,17+d)],'R')
    c.outline();return c

SCHOOL_PRINT={
 'dictionary':(frame_dictionary,'An alphabetical reference book highlights a dictionary entry.'),
 'diary':(frame_diary,'A dated personal journal receives a daily entry.'),
 'worksheet':(frame_worksheet,'An exercise sheet contains questions and completed answer boxes.'),
 'page':(frame_page,'One physical page turns in an open book.'),
 'paragraph':(frame_paragraph,'One complete paragraph is highlighted among separate text blocks.'),
 'sentence':(frame_sentence,'A sentence begins with a capital and ends with a full stop.'),
 'title':(frame_title,'A prominent title is identified above the body of a document.'),
 'chapter':(frame_chapter,'A new numbered chapter begins in an open book.'),
}
