"""Individually drawn computer and electronic-device scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_computer(f,n):
    c=Canvas();t=f/n
    c.rect(5,12,49,38,'D');c.rect(9,16,41,29,'B');c.rect(12,19,35,23,'C');c.rect(15,22,18,3,'W');c.rect(15,29,25,2,'W');c.rect(15,34,19,2,'W');c.rect(25,50,9,10,'N');c.rect(15,59,30,4,'D')
    c.rect(59,12,15,51,'D');c.rect(62,16,9,43,'N');c.rect(63,21,7,3,'D');c.rect(63,27,7,3,'D');c.rect(65,49,3,3,'G' if t<.5 else 'Y')
    poly(c,[(9,65),(47,65),(53,74),(5,74)],'N');c.rect(12,67,33,2,'D');c.rect(17,71,22,2,'D');c.outline();return c


def frame_laptop(f,n):
    c=Canvas();t=f/n
    poly(c,[(11,8),(67,8),(71,48),(9,48)],'D');poly(c,[(15,12),(63,12),(66,43),(14,43)],'B');c.rect(19,17,42,23,'C');c.rect(23,21,34,3,'W');c.rect(23,28,21,2,'W');c.rect(23,33,28,2,'W')
    poly(c,[(9,48),(71,48),(78,69),(2,69)],'N');poly(c,[(2,69),(78,69),(73,74),(7,74)],'D')
    for row in range(3):
        for col in range(10):c.rect(12+col*6-row,51+row*4,4,2,'D')
    c.rect(32,64,16,4,'W');d=round(8*sin(t*pi));c.rect(29+d,35,2,4,'D');c.outline();return c


def frame_keyboard(f,n):
    c=Canvas();t=f/n
    poly(c,[(7,21),(73,21),(77,62),(3,62)],'D');poly(c,[(10,24),(70,24),(73,58),(7,58)],'N')
    pressed=min(7,int(t*8))
    for row in range(4):
        for col in range(11):
            x=11+col*5-row//2;y=27+row*7;colr='B' if row==1 and col==pressed else 'W';c.rect(x,y,4,5,colr);c.rect(x,y+4,4,1,'n')
    c.rect(24,49,30,6,'W');c.rect(24,54,30,1,'n');c.outline();return c


def frame_screen(f,n):
    c=Canvas();t=f/n
    c.rect(5,12,70,53,'D');c.rect(9,16,62,45,'B');c.rect(12,19,56,39,'C');c.rect(12,48,56,10,'G');poly(c,[(12,48),(27,30),(43,48)],'g');poly(c,[(32,48),(51,25),(68,48)],'B');poly(c,[(45,32),(51,25),(57,33),(51,31)],'W');c.rect(17,23,8,8,'Y')
    d=round(4*sin(t*2*pi));c.rect(29+d,21,12,3,'W');c.rect(32+d,18,6,6,'W');c.rect(37,62,5,2,'G');c.rect(25,65,30,6,'N');c.outline();return c


def frame_mobile(f,n):
    c=Canvas();t=f/n
    # A compact mobile handset, with physical keypad and a small display.
    poly(c,[(22,5),(58,5),(63,10),(63,69),(58,75),(22,75),(17,69),(17,10)],'D');c.rect(21,9,38,61,'N');c.rect(25,13,30,24,'G');c.rect(28,16,24,18,'L');c.rect(31,20,16,2,'g');c.rect(31,26,10,2,'g');c.rect(35,39,10,5,'B')
    for row in range(4):
        for col in range(3):c.rect(25+col*11,46+row*5,8,4,'D')
    d=round(2*sin(t*2*pi));line(c,[(8,20+d),(5,26+d),(8,32+d)],'B',2);line(c,[(71,20-d),(75,26-d),(71,32-d)],'B',2);c.outline();return c


def frame_smartphone(f,n):
    c=Canvas();t=f/n
    poly(c,[(22,4),(58,4),(64,10),(64,70),(58,76),(22,76),(16,70),(16,10)],'D');c.rect(20,9,40,61,'B');c.rect(23,12,34,54,'C');c.rect(33,6,14,2,'N')
    for row in range(4):
        for col in range(3):
            x=26+col*10;y=17+row*11;cl=('G','R','P','B','Y','O')[(row*3+col)%6];c.rect(x,y,8,8,cl);c.rect(x+2,y+2,4,2,'W')
    x=26+min(2,int(t*3))*10;line(c,[(x-1,16),(x+8,16),(x+8,25),(x-1,25),(x-1,16)],'Y',1);c.rect(32,63,16,2,'W');c.outline();return c


def frame_tablet(f,n):
    c=Canvas();t=f/n
    poly(c,[(8,10),(72,10),(76,14),(76,66),(72,70),(8,70),(4,66),(4,14)],'D');c.rect(9,15,62,50,'B');c.rect(12,18,56,44,'W');c.rect(16,23,19,33,'L');c.rect(39,23,25,4,'B')
    for i,w in enumerate((23,17,22,19,24)):c.rect(39,31+i*5,w,2,'N')
    d=round(3*sin(t*pi));poly(c,[(18,48),(24,30+d),(33,48)],'G');c.rect(18,49,15,4,'T');c.rect(39,67,3,2,'N');c.outline();return c


def frame_device(f,n):
    c=Canvas();t=f/n
    # Several distinct electronic devices illustrate the broad device category.
    c.rect(5,8,42,33,'D');c.rect(8,11,36,26,'C');c.rect(13,16,25,3,'W');c.rect(13,22,18,2,'W');c.rect(20,41,10,7,'N');c.rect(13,48,24,4,'D')
    c.rect(55,7,17,35,'D');c.rect(58,11,11,24,'B');c.rect(62,37,4,2,'W')
    c.rect(8,58,27,15,'N');c.rect(12,61,19,9,'D');c.rect(14,64,3,3,'G');c.rect(25,64,3,3,'Y' if t<.5 else 'G');c.rect(45,53,27,22,'P');c.rect(49,56,19,16,'D');c.rect(52,59,13,10,'C');c.outline();return c

THINGS_COMPUTERS={
 'computer':(frame_computer,'A desktop computer consists of a monitor, tower and keyboard.'),
 'laptop':(frame_laptop,'An open portable laptop has an integrated screen, keyboard and trackpad.'),
 'keyboard':(frame_keyboard,'A standalone computer keyboard shows individual keys being pressed.'),
 'screen':(frame_screen,'A standalone display screen shows a colorful moving landscape.'),
 'mobile':(frame_mobile,'A compact portable mobile handset has a small display and physical keypad.'),
 'smartphone':(frame_smartphone,'A modern touchscreen smartphone displays a grid of application icons.'),
 'tablet':(frame_tablet,'A large handheld touchscreen tablet displays a reading page.'),
 'device':(frame_device,'A collection of distinct electronic devices represents the general device category.'),
}
