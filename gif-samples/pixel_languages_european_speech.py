"""Individually composed European-language communication scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_languages_romance import lettering,GLYPHS
from math import sin,pi

GLYPHS.update({'K':['101','101','110','101','101'],'W':['101','101','111','111','101'],'Y':['101','101','010','010','010'],'Ó':['010','001','010','101','101','101','010'],'Ń':['010','001','1001','1101','1011','1001','1001'],'Ü':['101','000','101','101','101','101','111']})


def frame_german(f,n):
    c=Canvas();t=f/n
    # A morning greeting is written across two lines of a speech bubble.
    c.rect(6,5,68,34,'W');lettering(c,20,10,'GUTEN',s=2);lettering(c,16,24,'MORGEN',s=2);poly(c,[(19,39),(31,39),(25,46)],'W');c.rect(12,46,19,17,'E');c.rect(12,46,19,5,'h');c.rect(9,63,25,11,'B');c.rect(52,46,17,17,'S');c.rect(52,46,17,5,'H');c.rect(49,63,23,11,'G');d=round(4*sin(t*2*pi));line(c,[(33,66),(40,58),(43,49+d)],'E',4);c.outline();return c


def frame_dutch(f,n):
    c=Canvas();t=f/n
    # A Dutch expression of thanks accompanies a small gift exchange.
    c.rect(7,7,66,23,'W');lettering(c,10,14,'DANK JE',s=2);poly(c,[(47,30),(60,30),(54,38)],'W');c.rect(12,35,17,18,'S');c.rect(12,35,17,5,'A');c.rect(9,53,23,21,'P');c.rect(52,39,17,17,'E');c.rect(52,39,17,5,'h');c.rect(49,56,23,18,'G');d=round(6*sin(t*pi));c.rect(33+d,50,12,12,'Y');c.rect(38+d,50,3,12,'R');line(c,[(30,56),(33+d,57)],'S',4);line(c,[(51,59),(45+d,56)],'E',4);c.outline();return c


def frame_basque(f,n):
    c=Canvas();t=f/n
    # A Basque greeting, KAIXO, is used while welcoming another speaker.
    GLYPHS['X']=['101','101','010','101','101']
    c.rect(7,7,66,24,'W');lettering(c,21,14,'KAIXO',s=2);poly(c,[(20,31),(32,31),(25,40)],'W');c.rect(14,41,20,19,'E');c.rect(14,41,20,6,'H');c.rect(11,60,26,14,'B');c.rect(52,44,16,16,'S');c.rect(52,44,16,5,'A');c.rect(49,60,22,14,'P');d=round(5*sin(t*2*pi));line(c,[(35,63),(43,53),(41+d,41)],'E',4);c.outline();return c


def frame_polish(f,n):
    c=Canvas();t=f/n
    # DZIEŃ DOBRY uses the correct Polish acute accent on N.
    c.rect(5,5,70,37,'W');lettering(c,19,8,'DZIE',s=2);lettering(c,51,6,'Ń',s=2);lettering(c,20,27,'DOBRY',s=2);poly(c,[(50,42),(62,42),(57,49)],'W');c.rect(10,45,19,17,'S');c.rect(10,45,19,5,'H');c.rect(7,62,25,12,'G');c.rect(50,49,19,15,'E');c.rect(50,49,19,5,'h');c.rect(47,64,25,10,'B');d=round(3*sin(t*2*pi));line(c,[(49,65),(40,57),(38,49+d)],'E',4);c.outline();return c


def frame_turkish(f,n):
    c=Canvas();t=f/n
    # MERHABA identifies the Turkish greeting during a spoken exchange.
    c.rect(5,7,70,24,'W');lettering(c,13,14,'MERHABA',s=2);poly(c,[(19,31),(32,31),(24,40)],'W');c.rect(12,41,21,19,'S');c.rect(12,41,21,6,'h');c.rect(8,60,29,14,'R');c.rect(52,45,17,17,'E');c.rect(52,45,17,5,'H');c.rect(49,62,23,12,'B');h=2+round(2*(.5+.5*sin(t*6*pi)));c.rect(23,54,6,h,'H');c.outline();return c


def frame_greek(f,n):
    c=Canvas();t=f/n
    # Hand-drawn uppercase Greek ΓΕΙΑ (hello).
    c.rect(7,6,66,25,'W');line(c,[(20,24),(20,13),(27,13)],'D',2);lettering(c,32,14,'EIA',s=2);poly(c,[(48,31),(60,31),(55,40)],'W');c.rect(12,40,17,17,'E');c.rect(12,40,17,5,'h');c.rect(9,57,23,17,'G');c.rect(50,41,19,19,'S');c.rect(50,41,19,6,'H');c.rect(47,60,25,14,'B');d=round(4*sin(t*2*pi));line(c,[(48,64),(40,54),(42+d,43)],'S',4);c.outline();return c


def frame_russian(f,n):
    c=Canvas();t=f/n
    # The Cyrillic greeting ПРИВЕТ is drawn explicitly.
    c.rect(6,7,68,24,'W');x=15;y=13
    line(c,[(x,y+10),(x,y),(x+6,y),(x+6,y+10)],'D',2)
    lettering(c,x+9,y,'P',s=2)
    line(c,[(x+17,y),(x+17,y+10),(x+23,y),(x+23,y+10)],'D',2)
    lettering(c,x+27,y,'BET',s=2)
    poly(c,[(19,31),(31,31),(24,41)],'W');c.rect(12,42,19,19,'S');c.rect(12,42,19,6,'H');c.rect(9,61,25,13,'P');c.rect(52,44,17,17,'E');c.rect(52,44,17,5,'h');c.rect(49,61,23,13,'G');d=round(4*sin(t*2*pi));line(c,[(32,64),(40,54),(39+d,45)],'S',4);c.outline();return c


def frame_ukrainian(f,n):
    c=Canvas();t=f/n
    # The Ukrainian expression ДЯКУЮ (thank you) is drawn in Cyrillic.
    c.rect(5,7,70,25,'W');x=15;y=13
    line(c,[(x,y+10),(x+2,y),(x+6,y),(x+6,y+10)],'D',2);line(c,[(x-1,y+12),(x-1,y+10),(x+8,y+10),(x+8,y+12)],'D',2)
    line(c,[(x+18,y+10),(x+18,y),(x+12,y),(x+12,y+5),(x+18,y+5),(x+11,y+10)],'D',2)
    lettering(c,x+22,y,'K',s=2);line(c,[(x+31,y),(x+34,y+5),(x+37,y),(x+34,y+5),(x+31,y+10)],'D',2)
    line(c,[(x+41,y),(x+41,y+10)],'D',2);line(c,[(x+41,y+5),(x+45,y+5)],'D',2);line(c,[(x+45,y),(x+50,y),(x+50,y+10),(x+45,y+10),(x+45,y)],'D',2)
    poly(c,[(48,32),(60,32),(55,41)],'W');c.rect(10,40,18,19,'E');c.rect(10,40,18,5,'h');c.rect(7,59,24,15,'B');c.rect(50,43,19,18,'S');c.rect(50,43,19,5,'A');c.rect(47,61,25,13,'Y');d=round(4*sin(t*2*pi));line(c,[(49,65),(40,59),(38,51+d)],'S',4);c.outline();return c

LANGUAGES_EUROPEAN_SPEECH={
 'german':(frame_german,'Speakers exchange the German morning greeting Guten Morgen.'),
 'dutch':(frame_dutch,'A speaker thanks another in Dutch using Dank je.'),
 'basque':(frame_basque,'A speaker welcomes another in Basque using Kaixo.'),
 'polish':(frame_polish,'A speaker uses the Polish greeting Dzień dobry.'),
 'turkish':(frame_turkish,'A speaker uses the Turkish greeting Merhaba.'),
 'greek':(frame_greek,'A speaker uses the Greek greeting Γεια.'),
 'russian':(frame_russian,'A speaker uses the Russian greeting Привет.'),
 'ukrainian':(frame_ukrainian,'A speaker expresses thanks in Ukrainian using Дякую.'),
}
