"""Individually authored academic documents and information concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_report(f,n):
    c=Canvas();t=f/n
    # A formal report contains a cover, findings and a small results table.
    c.rect(8,10,53,64,'B');c.rect(15,5,57,65,'N');c.rect(18,8,51,59,'W')
    c.rect(24,14,39,6,'D');c.rect(24,24,29,2,'N');c.rect(24,28,34,2,'N')
    c.rect(24,36,39,21,'D');c.rect(26,38,35,17,'W');c.rect(26,38,35,5,'C')
    for x in (37,49):c.rect(x,38,1,17,'D')
    for y in (43,49):c.rect(26,y,35,1,'D')
    for i in range(3):
        if i<=int(t*3):c.rect(28+i*12,46,6,2,'G');c.rect(28+i*12,52,5,2,'B')
    c.rect(24,61,30,2,'D');c.outline();return c


def frame_summary(f,n):
    c=Canvas();t=f/n
    # A long original text is condensed into a short document preserving its main points.
    c.rect(5,5,32,55,'N');c.rect(8,8,26,49,'W');c.rect(12,13,18,4,'B')
    for i in range(7):c.rect(12,22+i*4,18-i%3*3,2,'D')
    c.rect(43,34,32,38,'G');c.rect(46,37,26,32,'W');c.rect(50,42,18,4,'B')
    for i in range(3):
        if t>.2+i*.18:c.rect(50,51+i*5,17-i*2,2,'D')
    d=round(3*sin(t*2*pi));poly(c,[(38,15+d),(49,15+d),(49,10+d),(61,22+d),(49,34+d),(49,29+d),(38,29+d)],'O')
    c.outline();return c


def frame_summarise(f,n):
    c=Canvas();t=f/n
    # Important information is selected from a long passage and transferred into three brief points.
    c.rect(6,5,68,31,'W');c.rect(6,5,68,4,'B')
    for i in range(5):c.rect(12,12+i*4,53-i%3*8,2,'D')
    for i,y in enumerate((12,20,28)):
        if t>.08+i*.13:c.rect(11,y-1,24+i*6,4,'Y');c.rect(12,y,21+i*6,2,'D')
    line(c,[(40,38),(40,47)],'O',3);poly(c,[(34,44),(46,44),(40,52)],'O')
    c.rect(13,54,54,20,'W')
    for i in range(3):
        if t>.4+i*.13:c.rect(17,58+i*5,3,3,'G');c.rect(24,58+i*5,33-i*5,2,'D')
    c.outline();return c


def frame_introduction(f,n):
    c=Canvas();t=f/n
    # The opening section of a composition is highlighted before its body and conclusion.
    c.rect(7,5,66,70,'N');c.rect(10,8,60,64,'W');c.rect(19,13,42,5,'B')
    c.rect(15,23,50,14,'L');c.rect(19,26,42,2,'D');c.rect(19,31,34,2,'D')
    for y in range(43,67,5):c.rect(16,y,48-(y%3)*6,2,'N')
    d=round(3*sin(t*2*pi));poly(c,[(5,25+d),(10,25+d),(10,21+d),(19,29+d),(10,37+d),(10,33+d),(5,33+d)],'O')
    c.outline();return c


def frame_information(f,n):
    c=Canvas();t=f/n
    # An information panel offers a map and several factual details.
    c.rect(6,5,68,70,'B');c.rect(10,9,60,62,'W');c.rect(14,13,15,16,'C')
    c.rect(20,15,3,3,'W');c.rect(20,20,3,7,'W');c.rect(17,20,6,2,'W');c.rect(17,26,9,2,'W')
    c.rect(34,15,30,4,'D');c.rect(34,23,24,2,'N')
    c.rect(15,35,24,30,'L');line(c,[(18,59),(26,48),(35,52),(35,40)],'G',2);line(c,[(19,39),(33,62)],'C',3)
    for i in range(4):c.rect(45,37+i*7,4,4,'B');c.rect(52,38+i*7,12-(i%2)*3,2,'D')
    d=round(2*sin(t*2*pi));poly(c,[(28,40+d),(34,46+d),(28,55+d),(22,46+d)],'R');c.rect(26,45+d,4,4,'W');c.outline();return c


def frame_journal(f,n):
    c=Canvas();t=f/n
    # An academic periodical contains multiple articles, charts and an issue number.
    c.rect(8,5,64,70,'P');c.rect(12,9,56,62,'W');c.rect(12,9,56,13,'p');c.rect(18,13,34,5,'W');c.rect(58,13,5,5,'Y')
    c.rect(17,28,46,3,'D');c.rect(17,34,20,17,'C');c.rect(20,44,4,7,'B');c.rect(26,39,4,12,'G');c.rect(32,36,3,15,'P')
    for y in (34,39,44,49):c.rect(42,y,21,2,'N')
    c.rect(17,56,46,3,'D');c.rect(17,63,38,2,'N')
    d=round(5*sin(t*2*pi));poly(c,[(67,71),(54-d,71),(67,59-d)],'N');c.outline();return c


def frame_quote(f,n):
    c=Canvas();t=f/n
    # A speaker's exact words are copied into a document and enclosed in quotation marks.
    c.rect(8,9,18,19,'S');c.rect(8,9,18,5,'H');c.rect(20,18,3,3,'K');c.rect(6,28,22,22,'G')
    poly(c,[(31,5),(75,5),(75,28),(45,28),(33,36),(36,28),(31,28)],'W');c.rect(38,12,30,3,'B');c.rect(38,19,21,3,'B')
    c.rect(12,47,56,27,'N');c.rect(15,50,50,21,'W')
    if t>.25:
        for x in (19,24):c.rect(x,54,3,5,'D');c.rect(x,57,2,4,'D')
        c.rect(30,55,26,3,'B');c.rect(30,61,18,3,'B')
        for x in (57,61):c.rect(x,59,3,5,'D');c.rect(x+1,63,2,3,'D')
    d=round(4*sin(t*2*pi));line(c,[(44,33),(44,42+d)],'O',2);poly(c,[(39,39+d),(49,39+d),(44,47+d)],'O');c.outline();return c


def frame_quotation(f,n):
    c=Canvas();t=f/n
    # A quotation is a distinct passage between a pair of enlarged quotation marks.
    c.rect(5,12,70,56,'W');c.rect(5,12,70,5,'N')
    for x in (12,22):c.rect(x,22,7,9,'P');poly(c,[(x,30),(x+5,30),(x,37)],'P')
    c.rect(16,41,48,3,'D');c.rect(16,48,39,3,'D')
    for x in (53,63):c.rect(x,54,7,8,'P');poly(c,[(x+2,61),(x+7,61),(x+2,67)],'P')
    d=round(2*sin(t*2*pi));line(c,[(10-d,38),(10-d,53),(70+d,53),(70+d,38)],'O',2)
    c.outline();return c

SCHOOL_DOCUMENTS={
 'report':(frame_report,'A formal report contains findings and a results table.'),
 'summary':(frame_summary,'A short document preserves the main points of a longer original text.'),
 'summarise':(frame_summarise,'Key points are selected from a long passage and condensed into three brief points.'),
 'introduction':(frame_introduction,'The opening section of a composition is highlighted.'),
 'information':(frame_information,'An information panel provides factual details and a map.'),
 'journal':(frame_journal,'An academic periodical contains multiple articles and a chart.'),
 'quote':(frame_quote,'A speaker’s exact words are copied into a document between quotation marks.'),
 'quotation':(frame_quotation,'A distinct passage is enclosed by enlarged quotation marks.'),
}
