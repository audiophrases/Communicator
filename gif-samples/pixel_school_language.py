"""Individually authored language-learning concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_spell(f,n):
    c=Canvas();t=f/n
    # Separate letters assemble in their correct order to spell CAT.
    for i,x in enumerate((7,29,51)):
        y=31+round(10*(1-min(1,max(0,t*3-i*.5))))
        c.rect(x,y,21,27,'B');c.rect(x+2,y+2,17,23,'W')
        if i==0:line(c,[(x+15,y+7),(x+7,y+7),(x+6,y+9),(x+6,y+18),(x+8,y+20),(x+15,y+20)],'D',2)
        elif i==1:line(c,[(x+5,y+20),(x+10,y+7),(x+15,y+20)],'D',2);line(c,[(x+7,y+15),(x+13,y+15)],'D',2)
        else:line(c,[(x+5,y+7),(x+16,y+7)],'D',2);line(c,[(x+10,y+7),(x+10,y+20)],'D',2)
    poly(c,[(27,15),(27,5),(36,12),(44,12),(53,5),(53,22),(45,27),(35,27),(27,22)],'T');c.rect(33,16,3,3,'K');c.rect(45,16,3,3,'K');c.rect(39,20,3,3,'K')
    x=17+22*min(2,int(t*3));line(c,[(x-7,65),(x+7,65)],'O',3)
    c.outline();return c


def frame_spelling(f,n):
    c=Canvas();t=f/n
    # The incorrect ordering of letters is amended on a written spelling exercise.
    c.rect(7,5,66,70,'N');c.rect(10,8,60,64,'W')
    # Incorrect form: B O O K with the final two letters reversed (B O K O).
    def letter(x,y,ch,col):
        if ch=='B':line(c,[(x,y+12),(x,y),(x+7,y),(x+9,y+3),(x+7,y+6),(x,y+6),(x+7,y+6),(x+9,y+9),(x+7,y+12),(x,y+12)],col,2)
        elif ch=='O':line(c,[(x,y+2),(x+2,y),(x+7,y),(x+9,y+2),(x+9,y+10),(x+7,y+12),(x+2,y+12),(x,y+10),(x,y+2)],col,2)
        else:line(c,[(x,y),(x,y+12)],col,2);line(c,[(x+9,y),(x,y+6),(x+9,y+12)],col,2)
    for i,ch in enumerate('BOKO'):letter(16+i*13,18,ch,'D')
    if t>.2:line(c,[(40,16),(65,32)],'R',2);line(c,[(65,16),(40,32)],'R',2)
    for i,ch in enumerate('BOOK'):
        if t>.35+i*.1:letter(16+i*13,43,ch,'G')
    if t>.8:line(c,[(32,63),(38,68),(48,59)],'G',3)
    c.outline();return c


def frame_pronounce(f,n):
    c=Canvas();t=f/n
    # A close-up of a speaking mouth produces a sound, with lips changing shape.
    poly(c,[(15,8),(53,8),(66,20),(66,42),(54,53),(22,53),(10,41),(10,20)],'S');c.rect(14,8,43,9,'H');c.rect(24,25,5,5,'K');c.rect(45,25,5,5,'K')
    d=round(4*sin(t*4*pi));poly(c,[(23,38),(33,34-d),(45,34-d),(56,38),(45,44+d),(33,44+d)],'r');c.rect(32,38-d,14,5+2*d,'K');c.rect(33,38-d,12,2,'W')
    c.rect(18,54,39,20,'B')
    for i in range(3):
        x=60+i*6;y=39;h=3+int((t*15+i*4)%8);line(c,[(x,y-h),(x,y+h)],'O',2)
    c.outline();return c


def frame_pronunciation(f,n):
    c=Canvas();t=f/n
    # A language learner listens to and repeats a model pronunciation of a word.
    c.rect(5,6,70,25,'N');c.rect(8,9,64,19,'W')
    # A conventional phonetic transcription /a/ appears on a reference card.
    line(c,[(18,13),(13,24)],'D',2);line(c,[(36,15),(28,15),(26,18),(26,23),(34,23),(36,19),(36,15),(36,24)],'D',2);line(c,[(48,13),(43,24)],'D',2)
    c.rect(12,40,22,22,'E');c.rect(12,40,22,6,'h');c.rect(25,51,4,4,'K');c.rect(10,62,27,13,'G')
    line(c,[(12,49),(12,39),(23,34),(34,39),(34,49)],'D',3);c.rect(9,46,5,9,'B');c.rect(33,46,5,9,'B')
    for i in range(5):
        x=44+i*6;h=2+round(5*abs(sin(t*4*pi+i)));c.rect(x,51-h,3,2*h+1,'P')
    c.rect(44,63,29,3,'N');c.rect(44,63,round(29*t)+1,3,'G')
    c.outline();return c


def frame_translate(f,n):
    c=Canvas();t=f/n
    # A familiar object is represented by equivalent words in two languages.
    c.rect(7,7,66,22,'W');c.rect(7,51,66,22,'W');c.rect(7,7,5,22,'B');c.rect(7,51,5,22,'R')
    # EN: CAT; FR: CHAT, using compact manually drawn pixel lettering.
    def glyph(x,y,ch):
        shapes={'C':[(8,0),(1,0),(0,2),(0,9),(1,11),(8,11)],'A':[(0,11),(4,0),(8,11),(6,6),(2,6)],'T':[(0,0),(8,0),(4,0),(4,11)],'H':[(0,0),(0,11),(0,5),(8,5),(8,0),(8,11)]}
        line(c,[(x+a,y+b) for a,b in shapes[ch]],'D',2)
    for i,ch in enumerate('CAT'):glyph(23+i*12,12,ch)
    for i,ch in enumerate('CHAT'):
        if t>.22+i*.13:glyph(18+i*12,56,ch)
    d=round(3*sin(t*2*pi));line(c,[(33,32),(33,45+d)],'G',3);poly(c,[(28,40+d),(38,40+d),(33,49+d)],'G')
    line(c,[(49,47),(49,34-d)],'O',3);poly(c,[(44,39-d),(54,39-d),(49,30-d)],'O')
    c.outline();return c


def frame_language(f,n):
    c=Canvas();t=f/n
    # Two distinct language systems are represented by different scripts in speech bubbles.
    for x,col,skin,hair in ((18,'B','E','h'),(61,'G','S','H')):
        c.rect(x-9,38,19,19,skin);c.rect(x-9,38,19,6,hair);c.rect(x-5,48,3,3,'K');c.rect(x+3,48,3,3,'K');c.rect(x-12,57,25,17,col)
    poly(c,[(5,5),(36,5),(36,25),(22,25),(18,34),(13,25),(5,25)],'W');poly(c,[(44,5),(75,5),(75,25),(66,25),(61,34),(57,25),(44,25)],'W')
    line(c,[(11,20),(18,10),(25,20)],'B',2);line(c,[(14,16),(22,16)],'B',2)
    line(c,[(51,12),(69,12)],'G',2);line(c,[(60,8),(60,22)],'G',2);line(c,[(53,15),(67,22)],'G',2);line(c,[(67,15),(53,22)],'G',2)
    x=20 if t<.5 else 60;c.rect(x-8,28,16,3,'O');c.outline();return c


def frame_spoken(f,n):
    c=Canvas();t=f/n
    # Audible speech is contrasted with a written page; the sound is emphasized.
    c.rect(8,16,27,29,'S');c.rect(8,16,27,7,'H');c.rect(25,31,5,4,'K');c.rect(6,45,32,28,'P')
    d=round(2*sin(t*4*pi));c.rect(28,38-d,8,4+2*d,'K')
    for i in range(3):x=40+i*5;h=3+i*2+round(2*sin(t*2*pi));line(c,[(x,37-h),(x+2,37),(x,37+h)],'O',2)
    c.rect(59,13,16,32,'N');c.rect(61,15,12,28,'W')
    for y in range(19,40,5):c.rect(63,y,8,2,'N')
    line(c,[(12,5),(51,5),(51,12)],'G',3);c.outline();return c


def frame_written(f,n):
    c=Canvas();t=f/n
    # A written message remains visible as a pen completes its final line.
    c.rect(8,7,59,68,'N');c.rect(11,10,53,62,'W');c.rect(17,16,36,5,'B')
    for y in (28,36,44,52):c.rect(17,y,39-(y%3)*3,3,'D')
    d=round(30*min(1,t*1.7));c.rect(17,61,d+1,3,'D');x=17+d
    poly(c,[(x,61),(x+13,38),(x+19,42),(x+6,64)],'B');poly(c,[(x,61),(x+6,64),(x-2,68)],'N');c.rect(x-2,66,3,3,'K')
    c.outline();return c

SCHOOL_LANGUAGE={
 'spell':(frame_spell,'Separate letters assemble in their correct order to spell CAT.'),
 'spelling':(frame_spelling,'An incorrectly spelled word is replaced with the correct arrangement of letters.'),
 'pronounce':(frame_pronounce,'A speaking mouth changes shape while producing a sound.'),
 'pronunciation':(frame_pronunciation,'A learner listens to and repeats a reference pronunciation.'),
 'translate':(frame_translate,'Equivalent English and French words are connected across two language cards.'),
 'language':(frame_language,'Two speakers use different writing systems, representing different languages.'),
 'spoken':(frame_spoken,'Audible speech is emphasized in contrast to written text.'),
 'written':(frame_written,'A pen completes a permanent written message on a page.'),
}
