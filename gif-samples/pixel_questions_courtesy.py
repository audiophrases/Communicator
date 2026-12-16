"""Individually authored courtesy and conversational turn-taking scenes."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_thank_you(f,n):
    c=Canvas();t=f/n
    # Recipient expresses appreciation directly to the person offering a flower.
    draw_portrait(c,21,9,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    draw_portrait(c,59,9,shirt='G',shirt_sh='g',hair='A',expr='neutral')
    line(c,[(51,40),(59,45),(67,40)],'K',3)
    line(c,[(12,40),(21,44),(30,40)],'K',2)
    d=round(8*min(1,t*2));x=29+d
    line(c,[(x,70),(x+3,48)],'G',3)
    for dx,dy in ((-5,0),(5,0),(0,-5),(0,5)):c.rect(x+dx,y:=46+dy,7,7,'M')
    c.rect(x,46,6,6,'Y')
    line(c,[(15,58),(23,64),(x,64)],'S',5)
    line(c,[(65,58),(56,64),(x+4,64)],'E',5)
    if t>.5:poly(c,[(40,7),(34,3),(29,8),(31,14),(40,22),(49,14),(51,8),(46,3)],'R')
    c.outline();return c


def frame_thanks(f,n):
    c=Canvas();t=f/n
    # A small appreciative card opens to reveal a heart.
    c.rect(13,17,54,49,'W');c.rect(13,17,54,6,'B')
    d=round(19*(1-min(1,t*2)))
    poly(c,[(13,23),(40,40-d),(67,23),(67,34),(40,51-d),(13,34)],'C')
    poly(c,[(40,43),(30,34),(22,38),(22,47),(40,62),(58,47),(58,38),(50,34)],'R')
    for x,y in ((9,9),(70,10)):
        q=round(2*sin(t*2*pi));line(c,[(x,y-4-q),(x,y+4+q)],'Y',2);line(c,[(x-4-q,y),(x+4+q,y)],'Y',2)
    c.outline();return c


def frame_dear(f,n):
    c=Canvas();t=f/n
    # Affectionate letter addressed to a loved one, represented by a portrait and heart.
    c.rect(8,9,64,64,'W');c.rect(8,9,64,6,'P')
    poly(c,[(17,21),(32,21),(37,27),(37,38),(29,44),(19,44),(13,38),(13,27)],'S')
    c.rect(16,21,18,6,'H');c.rect(19,31,3,3,'K');c.rect(29,31,3,3,'K');line(c,[(21,38),(26,40),(31,38)],'K',1)
    d=round(2*sin(t*2*pi));poly(c,[(54,30),(47,23-d),(42,28),(42,35),(54,46+d),(66,35),(66,28),(61,23-d)],'M')
    for y in (52,58,64):c.rect(16,y,48 if y!=64 else 30,2,'N')
    c.outline();return c


def frame_no_problem(f,n):
    c=Canvas();t=f/n
    # A spilled drink is cleaned up, followed by a reassuring gesture.
    c.rect(4,58,72,8,'T');c.rect(10,66,5,10,'t');c.rect(65,66,5,10,'t')
    poly(c,[(8,40),(27,45),(24,55),(6,50)],'B')
    w=round(24*(1-min(1,t*2)));poly(c,[(29,54),(29+w,54),(35+w,58),(28,58)],'C')
    draw_portrait(c,48,3,shirt='G',shirt_sh='g',hair='h',expr='neutral')
    line(c,[(39,34),(48,39),(57,34)],'K',3)
    x=30+round(22*t);c.rect(x,51,14,7,'Y')
    if t>.55:line(c,[(7,16),(14,24),(27,9)],'G',4)
    c.outline();return c


def frame_one_moment(f,n):
    c=Canvas();t=f/n
    # A raised index finger asks someone to wait briefly, beside a small timer.
    poly(c,[(9,70),(9,44),(15,39),(21,43),(21,12),(25,6),(30,9),(31,35),(38,33),(44,38),(50,39),(54,45),(50,61),(44,70)],'S')
    line(c,[(31,35),(31,49),(39,50)],'s',2);line(c,[(44,39),(44,52)],'s',2)
    c.rect(13,67,30,7,'B')
    x,y=62,22
    poly(c,[(x+round(13*cos(i*pi/8)),y+round(13*sin(i*pi/8))) for i in range(16)],'N')
    poly(c,[(x+round(10*cos(i*pi/8)),y+round(10*sin(i*pi/8))) for i in range(16)],'W')
    a=t*2*pi;line(c,[(x,y),(x+round(7*sin(a)),y-round(7*cos(a)))],'R',2)
    c.outline();return c


def frame_my_turn(f,n):
    c=Canvas();t=f/n
    # The foreground participant receives the playing token from another player.
    draw_portrait(c,40,7,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    line(c,[(31,39),(40,44),(49,39)],'K',2)
    c.rect(7,58,66,14,'T');c.rect(11,60,58,9,'L')
    x=13+round(27*min(1,t*2));c.rect(x,53,10,10,'R')
    line(c,[(6,54),(x,56)],'E',4)
    poly(c,[(34,75),(34,69),(28,69),(40,58),(52,69),(46,69),(46,75)],'G')
    c.outline();return c


def frame_your_turn(f,n):
    c=Canvas();t=f/n
    # A game token moves away from the viewer toward the other participant.
    draw_portrait(c,40,5,shirt='P',shirt_sh='p',hair='A',expr='neutral')
    line(c,[(31,37),(40,42),(49,37)],'K',2)
    c.rect(7,54,66,20,'T');c.rect(11,57,58,13,'L')
    y=67-round(16*min(1,t*2));c.rect(35,y,10,10,'G')
    poly(c,[(23,76),(24,69),(34,65),(44,65),(48,70),(43,76)],'S')
    poly(c,[(55,48),(55,39),(49,39),(60,28),(71,39),(65,39),(65,48)],'O')
    c.outline();return c

COURTESY={
 'thank you':(frame_thank_you,'Two people exchange a flower and an appreciative smile.'),
 'thanks':(frame_thanks,'An appreciative card opens to reveal a heart.'),
 'dear':(frame_dear,'An affectionate letter contains a portrait of its recipient and a heart.'),
 'no problem':(frame_no_problem,'A small spill is cleaned up without distress and a reassuring smile follows.'),
 'one moment':(frame_one_moment,'A raised index finger requests a brief wait beside a small timer.'),
 'my turn':(frame_my_turn,'A playing token moves toward the foreground participant.'),
 'your turn':(frame_your_turn,'A game token is passed toward the other participant.'),
}
