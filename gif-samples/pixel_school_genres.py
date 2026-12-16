"""Individually authored literary genres and written compositions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_novel(f,n):
    c=Canvas();t=f/n
    # A substantial bound novel with a story illustration and many pages.
    poly(c,[(13,8),(60,8),(71,17),(71,67),(60,75),(13,75)],'B');c.rect(17,12,43,59,'b');poly(c,[(60,12),(68,19),(68,65),(60,71)],'W')
    for x in (62,65):c.rect(x,21,1,44,'N')
    c.rect(22,17,33,7,'Y');c.rect(27,28,23,3,'W');c.rect(22,36,33,25,'C')
    poly(c,[(22,61),(22,49),(34,40),(43,53),(48,44),(55,51),(55,61)],'G');c.rect(43,39,7,7,'Y')
    d=round(3*sin(t*2*pi));poly(c,[(43,68),(50,68),(50,77+d),(47,74+d),(43,77+d)],'R')
    c.outline();return c


def frame_story(f,n):
    c=Canvas();t=f/n
    # A short illustrated story unfolds in three successive scenes.
    for i,x in enumerate((5,29,53)):
        c.rect(x,12,22,44,'N');c.rect(x+2,14,18,40,'C');c.rect(x+2,43,18,11,'G')
        if i==0:
            c.rect(x+5,28,12,15,'T');poly(c,[(x+3,28),(x+11,19),(x+19,28)],'R');c.rect(x+9,35,5,8,'D')
        elif i==1:
            c.rect(x+5,18,5,25,'H');c.rect(x+2,15,12,14,'G');c.rect(x+13,32,5,6,'S');c.rect(x+12,38,7,10,'P')
        else:
            c.rect(x+5,28,12,15,'T');poly(c,[(x+3,28),(x+11,19),(x+19,28)],'R');c.rect(x+9,34,6,9,'Y');c.rect(x+14,16,5,5,'Y')
    x=16+24*min(2,int(t*3));line(c,[(x-8,63),(x+8,63)],'O',4)
    line(c,[(10,72),(68,72)],'N',2);poly(c,[(64,68),(73,72),(64,76)],'N');c.outline();return c


def frame_fiction(f,n):
    c=Canvas();t=f/n
    # An imaginary dragon emerges from a storybook, distinguishing fiction from factual writing.
    poly(c,[(5,47),(39,53),(75,47),(75,68),(40,75),(5,68)],'W');line(c,[(40,53),(40,75)],'N',2)
    for y in (57,63):c.rect(10,y,22,2,'N');c.rect(48,y,20,2,'N')
    d=round(4*sin(t*2*pi));poly(c,[(31,34),(14,9+d),(10,32),(25,45)],'G');poly(c,[(44,34),(66,9-d),(71,32),(52,45)],'G')
    poly(c,[(29,22),(46,22),(53,30),(64,30),(64,42),(50,45),(47,53),(29,53),(23,40)],'g');poly(c,[(29,22),(34,13),(39,22),(45,13),(49,24)],'Y');c.rect(44,29,5,5,'W');c.rect(47,30,2,3,'K');c.rect(58,34,3,3,'K')
    c.outline();return c


def frame_poem(f,n):
    c=Canvas();t=f/n
    # A single poem has deliberately short lines arranged into two stanzas.
    c.rect(10,5,60,70,'N');c.rect(13,8,54,64,'W');c.rect(23,14,34,4,'P')
    for i,w in enumerate((31,22,31,22,27,19,27,19)):
        y=24+i*5+(5 if i>=4 else 0);c.rect(22,y,w,2,'D')
    i=min(7,int(t*8));y=24+i*5+(5 if i>=4 else 0);c.rect(18,y,2,3,'O');c.rect(22,y+3,(31,22,31,22,27,19,27,19)[i],1,'P')
    c.outline();return c


def frame_poetry(f,n):
    c=Canvas();t=f/n
    # A collection of verse combines rhythmic line patterns with imaginative imagery.
    poly(c,[(5,12),(39,18),(75,12),(75,67),(40,75),(5,67)],'W');line(c,[(40,18),(40,75)],'N',2)
    for x,y in ((11,25),(47,40)):
        for i,w in enumerate((20,13,20,13)):c.rect(x,y+i*5,w,2,'P')
    poly(c,[(53,22),(60,18),(68,24),(66,34),(56,36),(51,30)],'Y');c.rect(60,17,9,13,'W')
    d=round(2*sin(t*2*pi));poly(c,[(15,51),(21,44+d),(26,51),(21,58+d)],'B');line(c,[(19,61),(21,66),(24,61)],'G',2)
    c.outline();return c


def frame_poet(f,n):
    c=Canvas();t=f/n
    # A poet composes short rhythmic lines with a quill beside an inkwell.
    c.rect(8,9,26,26,'E');c.rect(8,9,26,7,'h');c.rect(13,23,4,4,'K');c.rect(27,23,4,4,'K');c.rect(6,35,30,31,'P')
    c.rect(4,67,72,8,'T');poly(c,[(34,31),(70,31),(74,66),(30,66)],'W')
    for i,w in enumerate((26,17,26,17)):
        if i<=int(t*4):c.rect(38,37+i*7,w,2,'D')
    x=43+round(8*sin(t*4*pi));y=42+round(16*t);line(c,[(29,42),(36,48),(x,y)],'E',5)
    poly(c,[(x,y),(x+6,y-23),(x+19,y-31),(x+15,y-16),(x+6,y-8)],'N');line(c,[(x,y),(x+15,y-26)],'D',1)
    c.rect(8,57,12,10,'D');c.rect(11,54,6,5,'N');c.outline();return c


def frame_essay(f,n):
    c=Canvas();t=f/n
    # A structured essay develops through introduction, body and conclusion.
    c.rect(8,4,64,72,'N');c.rect(11,7,58,66,'W');c.rect(21,12,38,5,'B')
    for y,col,rows in ((22,'G',2),(37,'P',4),(62,'O',2)):
        c.rect(16,y,3,rows*4-1,col)
        for i in range(rows):
            if t>.12+(y-22)*.01+i*.04:c.rect(23,y+i*4,38-i%2*8,2,'D')
    c.outline();return c


def frame_article(f,n):
    c=Canvas();t=f/n
    # One article, including headline, illustration and text, is singled out on a newspaper.
    c.rect(5,5,70,70,'N');c.rect(8,8,64,64,'W');c.rect(13,13,54,6,'D');c.rect(13,23,54,2,'N')
    c.rect(13,29,25,5,'B');c.rect(13,38,25,15,'C');poly(c,[(13,53),(23,42),(30,49),(38,42),(38,53)],'G')
    for y in (57,62,67):c.rect(13,y,25,2,'D')
    for y in range(29,69,5):c.rect(44,y,23,2,'N')
    d=round(2*sin(t*2*pi));line(c,[(10-d,27),(40+d,27),(40+d,71),(10-d,71),(10-d,27)],'O',2)
    c.outline();return c

SCHOOL_GENRES={
 'novel':(frame_novel,'A substantial bound novel has an illustrated story cover and many pages.'),
 'story':(frame_story,'A short illustrated narrative unfolds in three successive scenes.'),
 'fiction':(frame_fiction,'An imaginary dragon emerges from an open storybook.'),
 'poem':(frame_poem,'A single poem consists of deliberately arranged short lines and stanzas.'),
 'poetry':(frame_poetry,'An open collection of verse combines rhythmic lines and imaginative imagery.'),
 'poet':(frame_poet,'A poet composes short rhythmic lines using a quill and inkwell.'),
 'essay':(frame_essay,'An essay develops through an introduction, body and conclusion.'),
 'article':(frame_article,'An individual newspaper article is highlighted, including headline, picture and text.'),
}
