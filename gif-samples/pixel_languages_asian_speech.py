"""Individual Asian-language communication scenes with script-specific cues. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_chinese(f,n):
    c=Canvas();t=f/n
    # Chinese written communication: 你好, hello, in a message exchanged between two people.
    c.rect(6,7,68,31,'W');c.rect(6,7,68,4,'G');x=18;y=15
    line(c,[(x+6,y),(x,y+9)],'D',2);line(c,[(x+4,y+5),(x+4,y+17)],'D',2);line(c,[(x+13,y),(x+9,y+7),(x+20,y+7)],'D',2);line(c,[(x+16,y+7),(x+16,y+17),(x+12,y+17)],'D',2);line(c,[(x+11,y+10),(x+8,y+15)],'D',2);line(c,[(x+19,y+10),(x+22,y+15)],'D',2)
    x=45;line(c,[(x+5,y),(x+1,y+11),(x+9,y+17)],'D',2);line(c,[(x,y+6),(x+10,y+6),(x+7,y+13),(x,y+17)],'D',2);line(c,[(x+12,y+2),(x+22,y+2),(x+17,y+8),(x+17,y+17),(x+13,y+17)],'D',2);line(c,[(x+10,y+10),(x+24,y+10)],'D',2)
    c.rect(10,45,21,19,'E');c.rect(10,45,21,6,'h');c.rect(7,64,27,10,'B');c.rect(52,45,17,19,'S');c.rect(52,45,17,6,'H');c.rect(49,64,23,10,'P');d=round(4*sin(t*2*pi));line(c,[(32,67),(40,57),(43,46+d)],'E',4);poly(c,[(20,38),(33,38),(25,45)],'W');c.outline();return c


def frame_mandarin(f,n):
    c=Canvas();t=f/n
    # Four contrasting pitch contours illustrate Mandarin lexical tones.
    c.rect(5,6,70,43,'W');c.rect(5,6,70,4,'B')
    contours=[[(11,18),(22,18)],[(28,30),(39,18)],[(45,23),(50,34),(56,22)],[(62,18),(72,32)]]
    k=min(3,int(t*4))
    for i,pts in enumerate(contours):
        x=8+i*17;c.rect(x,14,15,24,'Y' if i==k else 'L');line(c,pts,'R' if i==k else 'D',2)
        line(c,[(x+1,41),(x+4,38),(x+7,41),(x+10,38),(x+13,41)],'N',1)
    c.rect(13,52,15,13,'E');c.rect(13,52,15,4,'h');c.rect(10,65,21,9,'G');c.rect(52,52,15,13,'S');c.rect(52,52,15,4,'H');c.rect(49,65,21,9,'B');c.rect(33,54,14,9,'W');c.rect(36,57,8,2,'N');c.outline();return c


def frame_japanese(f,n):
    c=Canvas();t=f/n
    # Hand-drawn hiragana こんにちは, independent of installed system fonts.
    c.rect(5,6,70,29,'W');poly(c,[(19,35),(32,35),(24,43)],'W')
    # こ
    line(c,[(10,15),(16,14),(20,15),(17,18)],'D',1)
    line(c,[(11,23),(10,26),(13,29),(19,29),(21,28)],'D',2)
    # ん
    line(c,[(30,13),(27,21),(24,29),(28,23),(30,22),(32,24),(32,28),(35,30),(38,27),(39,23)],'D',2)
    # に
    line(c,[(41,14),(40,22),(41,29),(43,26)],'D',1)
    line(c,[(45,17),(50,16),(52,17)],'D',1)
    line(c,[(45,24),(45,27),(48,29),(53,28)],'D',1)
    # ち
    line(c,[(54,16),(62,15)],'D',1)
    line(c,[(58,12),(57,19),(55,23),(59,21),(62,22),(63,25),(61,28),(56,30)],'D',1)
    # は
    line(c,[(65,14),(64,22),(65,29),(67,26)],'D',1)
    line(c,[(68,18),(73,17)],'D',1)
    line(c,[(71,13),(71,26),(69,29),(67,27),(69,24),(73,26)],'D',1)
    c.rect(12,44,19,19,'E');c.rect(12,44,19,6,'h');c.rect(8,63,27,11,'B');c.rect(51,45,18,18,'S');c.rect(51,45,18,5,'H');c.rect(48,63,24,11,'P');q=round(3*sin(t*2*pi));line(c,[(32,66),(40,58),(43,48+q)],'E',4);c.outline();return c


def frame_korean(f,n):
    c=Canvas();t=f/n
    # Hangul 안녕, an informal greeting, is built from its component strokes.
    c.rect(7,7,66,33,'W');c.rect(7,7,66,4,'P')
    # 안: ㅇ + ㅏ + ㄴ.
    line(c,[(18,16),(23,16),(25,19),(25,23),(22,25),(18,25),(16,22),(16,19),(18,16)],'D',2);line(c,[(30,14),(30,26)],'D',2);line(c,[(30,20),(35,20)],'D',2);line(c,[(19,29),(19,34),(32,34)],'D',2)
    # 녕: ㄴ + ㅕ + ㅇ.
    line(c,[(44,15),(44,24),(51,24)],'D',2);line(c,[(58,14),(58,26)],'D',2);line(c,[(53,18),(58,18)],'D',2);line(c,[(53,22),(58,22)],'D',2);line(c,[(48,28),(55,28),(58,31),(55,35),(48,35),(45,32),(48,28)],'D',2)
    poly(c,[(48,40),(60,40),(54,46)],'W');c.rect(12,45,18,18,'S');c.rect(12,45,18,6,'H');c.rect(9,63,24,11,'G');c.rect(51,47,18,16,'E');c.rect(51,47,18,5,'h');c.rect(48,63,24,11,'P');d=round(4*sin(t*2*pi));line(c,[(48,66),(40,57),(39+d,47)],'E',4);c.outline();return c

LANGUAGES_ASIAN_SPEECH={
 'chinese':(frame_chinese,'A Chinese-language written message contains the greeting 你好.'),
 'mandarin':(frame_mandarin,'Four pitch contours represent Mandarin lexical tones during a language interaction.'),
 'japanese':(frame_japanese,'A speaker uses the Japanese hiragana greeting こんにちは.'),
 'korean':(frame_korean,'A speaker uses the Korean Hangul greeting 안녕.'),
}
