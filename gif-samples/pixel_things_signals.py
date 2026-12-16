"""Individually drawn signals, controls and written symbols. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_bell(f,n):
    c=Canvas();t=f/n;d=round(4*sin(t*4*pi))
    c.rect(35,7,10,9,'H');poly(c,[(30,16),(50,16),(58,24),(60,44),(67,57),(13,57),(20,44),(22,24)],'Y');poly(c,[(50,17),(58,24),(60,44),(67,57),(53,57),(48,42)],'y');line(c,[(27,25),(25,42)],'L',4);c.rect(11,54,58,8,'O');c.rect(35+d,62,10,9,'H');c.rect(37+d,64,6,5,'Y')
    for side in (-1,1):
        x=40+side*28;line(c,[(x,19),(x+side*5,25),(x+side*5,36)],'N',2)
    c.outline();return c


def frame_press(f,n):
    c=Canvas();t=f/n
    # A fingertip depresses a physical spring-loaded button.
    c.rect(8,49,64,25,'D');c.rect(12,53,56,17,'N');d=round(8*sin(t*pi));c.rect(22,38+d,36,13-d,'r');c.rect(22,35+d,36,7,'R');c.rect(27,36+d,26,3,'M')
    poly(c,[(33,5+d),(47,5+d),(49,12+d),(49,31+d),(45,38+d),(35,38+d),(31,31+d),(31,12+d)],'S');c.rect(35,7+d,10,9,'L')
    if d>5:c.rect(62,57,5,5,'G')
    else:c.rect(62,57,5,5,'Y')
    c.outline();return c


def frame_ring(f,n):
    c=Canvas();t=f/n
    # A telephone rings with vibration and radiating sound marks.
    d=round(2*sin(t*10*pi));c.rect(22+d,8,36,64,'D');c.rect(26+d,13,28,51,'B');c.rect(36+d,10,8,2,'N');c.rect(36+d,67,8,2,'N');c.rect(29+d,22,22,32,'G')
    poly(c,[(34+d,27),(39+d,25),(42+d,32),(39+d,36),(43+d,41),(47+d,38),(50+d,44),(45+d,49),(39+d,47),(32+d,39),(30+d,32)],'W')
    for i,r in enumerate((7,13)):
        if int(t*8)%2 or i==0:
            line(c,[(20-r,23),(15-r,29),(15-r,40),(20-r,46)],'O',2);line(c,[(60+r,23),(65+r,29),(65+r,40),(60+r,46)],'O',2)
    c.outline();return c


def frame_record(f,n):
    c=Canvas();t=f/n
    # Audio recording: a microphone feeds a growing waveform into a recorder.
    c.rect(5,6,70,68,'D');c.rect(9,10,62,60,'N');c.rect(14,15,52,36,'K');c.rect(20,19,7,7,'R' if int(t*4)%2 else 'r');c.rect(32,21,24,3,'W')
    pts=[(x,37+round(9*sin(x*1.2)*sin(x*.28))) for x in range(18,18+max(2,round(43*t)))];line(c,pts,'G',2)
    c.rect(34,54,12,10,'D');c.rect(37,54,6,6,'W');c.rect(22,55,7,8,'R');c.rect(51,55,7,8,'B');c.outline();return c


def frame_number(f,n):
    c=Canvas();t=f/n
    # A number display cycles through three distinct numerals.
    c.rect(7,10,66,60,'N');c.rect(11,14,58,42,'K');d=min(2,int(t*3))
    segments=[((27,20),(51,20)),((53,22),(53,33)),((53,37),(53,48)),((27,50),(51,50)),((25,37),(25,48)),((25,22),(25,33)),((27,35),(51,35))]
    enabled=((1,2),(0,1,6,4,3),(0,1,6,2,3))[d]
    for i,(a,b) in enumerate(segments):line(c,[a,b],'C' if i in enabled else 'D',4)
    for x in (20,36,52):c.rect(x,60,8,5,'D')
    c.outline();return c


def frame_word(f,n):
    c=Canvas();t=f/n
    # A single word is isolated from a row of surrounding written words.
    c.rect(6,13,68,54,'N');c.rect(9,16,62,48,'W');c.rect(13,22,18,3,'N');c.rect(36,22,30,3,'N');c.rect(13,54,25,3,'N');c.rect(42,54,24,3,'N')
    # CAT is an example of a word, not the target vocabulary label.
    line(c,[(29,32),(18,32),(15,36),(15,44),(18,47),(29,47)],'D',3);line(c,[(33,47),(39,32),(45,47)],'D',3);line(c,[(35,41),(43,41)],'D',2);line(c,[(49,32),(65,32)],'D',3);line(c,[(57,32),(57,47)],'D',3)
    d=round(2*sin(t*2*pi));line(c,[(12,29-d),(68,29-d),(68,50+d),(12,50+d),(12,29-d)],'O',2);c.outline();return c


def frame_english(f,n):
    c=Canvas();t=f/n
    # English language is shown through an example greeting and a language-learning book.
    c.rect(8,35,23,27,'S');c.rect(8,35,23,6,'A');c.rect(12,46,4,3,'K');c.rect(23,46,4,3,'K');line(c,[(15,56),(20,58),(25,56)],'K',1);poly(c,[(10,62),(29,62),(38,74),(3,74)],'G')
    poly(c,[(23,6),(72,6),(76,12),(76,31),(70,36),(41,36),(28,44),(31,36),(23,31)],'W')
    # HELLO, drawn as compact letterforms rather than a flag equating language with nationality.
    x=28;y=16
    line(c,[(x,y),(x,y+11)],'B',2);line(c,[(x+6,y),(x+6,y+11)],'B',2);line(c,[(x,y+5),(x+6,y+5)],'B',2)
    x=38;line(c,[(x+6,y),(x,y),(x,y+11),(x+6,y+11)],'B',2);line(c,[(x,y+5),(x+5,y+5)],'B',2)
    for x in (48,56):line(c,[(x,y),(x,y+11),(x+5,y+11)],'B',2)
    x=65;line(c,[(x,y),(x+6,y),(x+6,y+11),(x,y+11),(x,y)],'B',2)
    d=round(2*sin(t*2*pi));poly(c,[(40,48+d),(55,44+d),(72,48+d),(72,71+d),(55,67+d),(40,71+d)],'P');line(c,[(55,44+d),(55,67+d)],'L',2);c.outline();return c


def frame_site(f,n):
    c=Canvas();t=f/n
    # A recognizable web browser displays an individual website with navigation and content.
    c.rect(5,8,70,64,'D');c.rect(8,11,64,58,'W');c.rect(8,11,64,10,'N');c.rect(20,14,47,5,'L');c.rect(11,14,4,4,'B');c.rect(11,25,58,8,'P');c.rect(14,27,19,3,'W')
    for x in (41,50,59):c.rect(x,27,6,3,'W')
    c.rect(11,37,29,25,'C');poly(c,[(11,61),(24,43),(40,61)],'G');c.rect(44,37,22,4,'B');c.rect(44,46,22,2,'N');c.rect(44,52,17,2,'N');c.rect(44,58,20,2,'N')
    d=round(5*sin(t*pi));poly(c,[(51+d,58),(51+d,72),(56+d,67),(61+d,73),(64+d,70),(59+d,65),(65+d,64)],'D');c.outline();return c

THINGS_SIGNALS={
 'bell':(frame_bell,'A golden bell has a swinging clapper and sound marks.'),
 'press':(frame_press,'A fingertip visibly depresses a spring-loaded physical button.'),
 'ring':(frame_ring,'A vibrating telephone displays an incoming-call symbol and sound waves.'),
 'record':(frame_record,'An audio recorder captures a growing waveform, using the gravar sense.'),
 'number':(frame_number,'A segmented digital display cycles through the numerals one, two and three.'),
 'word':(frame_word,'The example word CAT is isolated from surrounding text.'),
 'english':(frame_english,'A speaker uses the English greeting HELLO alongside a language-learning book.'),
 'site':(frame_site,'A web browser displays an individual website, using the lloc web sense.'),
}
