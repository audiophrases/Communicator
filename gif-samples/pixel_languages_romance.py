"""Individually composed Romance-language communication scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi

# Small hand-drawn glyphs provide an authentic written-language cue rather
# than using national flags to represent languages.
GLYPHS={
 'A':['010','101','111','101','101'], 'B':['110','101','110','101','110'],
 'C':['011','100','100','100','011'], 'D':['110','101','101','101','110'],
 'E':['111','100','110','100','111'], 'F':['111','100','110','100','100'],
 'G':['011','100','101','101','011'], 'H':['101','101','111','101','101'],
 'I':['111','010','010','010','111'], 'J':['001','001','001','101','010'],
 'L':['100','100','100','100','111'], 'M':['101','111','111','101','101'],
 'N':['101','111','111','111','101'], 'O':['010','101','101','101','010'],
 'P':['110','101','110','100','100'], 'R':['110','101','110','101','101'],
 'S':['011','100','010','001','110'], 'T':['111','010','010','010','010'],
 'U':['101','101','101','101','111'], 'V':['101','101','101','101','010'],
 'Z':['111','001','010','100','111'], ' ':['000']*5,
 'À':['100','010','101','111','101','101'], 'Ă':['101','010','010','101','111','101','101']}

def lettering(c,x,y,word,col='D',s=2):
    for i,ch in enumerate(word):
        for yy,row in enumerate(GLYPHS[ch]):
            for xx,v in enumerate(row):
                if v=='1':c.rect(x+i*4*s+xx*s,y+yy*s,s,s,col)

def frame_catalan(f,n):
    c=Canvas();t=f/n
    # A classroom conversation uses the common Catalan greeting BON DIA.
    c.rect(6,7,68,31,'W');c.rect(6,7,68,4,'G');lettering(c,9,16,'BON DIA',s=2);poly(c,[(18,37),(31,37),(22,44)],'W');c.rect(14,44,16,15,'S');c.rect(14,44,16,5,'A');c.rect(11,59,22,15,'G');c.rect(52,44,15,15,'E');c.rect(52,44,15,5,'h');c.rect(49,59,21,15,'B');d=round(4*sin(t*2*pi));line(c,[(30,62),(38,54+d),(42,49+d)],'S',3);c.outline();return c


def frame_spanish(f,n):
    c=Canvas();t=f/n
    # A Spanish greeting and farewell are exchanged in a conversation.
    c.rect(7,7,31,20,'W');lettering(c,8,12,'HOLA',s=1);poly(c,[(15,27),(22,27),(17,34)],'W');c.rect(40,14,34,21,'L');lettering(c,43,20,'ADIOS',s=1);poly(c,[(58,35),(65,35),(64,42)],'L');c.rect(11,35,18,19,'E');c.rect(11,35,18,6,'h');c.rect(8,54,24,20,'B');c.rect(53,42,16,16,'S');c.rect(53,42,16,5,'H');c.rect(50,58,22,16,'P');d=round(3*sin(t*2*pi));line(c,[(30,58),(38,49),(39,40+d)],'E',4);c.outline();return c


def frame_french(f,n):
    c=Canvas();t=f/n
    # A speaker says BONJOUR in a speech bubble; a listener responds.
    c.rect(5,6,70,26,'W');lettering(c,12,14,'BONJOUR',s=2);poly(c,[(20,32),(32,32),(24,40)],'W');c.rect(12,40,20,20,'S');c.rect(12,40,20,6,'A');c.rect(9,60,26,14,'P');c.rect(52,44,17,17,'E');c.rect(52,44,17,5,'h');c.rect(49,61,23,13,'G');h=2+round(2*(.5+.5*sin(t*6*pi)));c.rect(23,53,6,h,'H');line(c,[(54,55),(58,57),(62,55)],'H',1);c.outline();return c


def frame_italian(f,n):
    c=Canvas();t=f/n
    # CIAO and GRAZIE identify a short Italian conversational exchange.
    c.rect(7,7,30,20,'W');lettering(c,12,13,'CIAO',s=1);c.rect(42,8,32,20,'W');lettering(c,46,14,'GRAZIE',s=1);poly(c,[(18,27),(26,27),(23,34)],'W');poly(c,[(54,28),(62,28),(58,35)],'W');c.rect(15,35,16,17,'E');c.rect(15,35,16,5,'H');c.rect(12,52,22,22,'G');c.rect(50,36,16,17,'S');c.rect(50,36,16,5,'A');c.rect(47,53,22,21,'R');d=round(3*sin(t*2*pi));line(c,[(32,56),(40,49),(40,40+d)],'E',4);c.outline();return c


def frame_portuguese(f,n):
    c=Canvas();t=f/n
    # OBRIGADO is a Portuguese expression of thanks in a spoken interaction.
    c.rect(5,8,70,25,'W');lettering(c,8,15,'OBRIGADO',s=2);poly(c,[(23,33),(35,33),(29,41)],'W');c.rect(13,42,18,18,'E');c.rect(13,42,18,5,'h');c.rect(10,60,24,14,'B');c.rect(52,43,16,17,'S');c.rect(52,43,16,5,'H');c.rect(49,60,22,14,'G');d=round(3*sin(t*2*pi));line(c,[(31,64),(39,58),(34,48+d)],'E',4);c.outline();return c


def frame_galician(f,n):
    c=Canvas();t=f/n
    # BO DIA is a Galician greeting displayed above a friendly conversation.
    c.rect(7,6,66,28,'W');lettering(c,17,14,'BO DIA',s=2);poly(c,[(49,34),(61,34),(56,43)],'W');c.rect(12,40,18,18,'S');c.rect(12,40,18,5,'H');c.rect(9,58,24,16,'P');c.rect(50,44,17,17,'E');c.rect(50,44,17,5,'h');c.rect(47,61,23,13,'B');d=round(3*sin(t*2*pi));line(c,[(49,63),(42,55),(40,46+d)],'E',4);c.outline();return c


def frame_romanian(f,n):
    c=Canvas();t=f/n
    # BUNĂ is a Romanian greeting; its distinctive breve is retained.
    c.rect(8,7,64,28,'W');lettering(c,24,12,'BUNĂ',s=2);poly(c,[(30,35),(43,35),(36,43)],'W');c.rect(28,44,24,20,'E');c.rect(28,44,24,6,'h');c.rect(24,64,32,10,'P');c.rect(34,53,3,3,'D');c.rect(43,53,3,3,'D');d=round(3*sin(t*2*pi));line(c,[(53,67),(63,56),(64,44+d)],'E',4);c.outline();return c

LANGUAGES_ROMANCE={
 'catalan':(frame_catalan,'A conversation uses the Catalan greeting Bon dia.'),
 'spanish':(frame_spanish,'Speakers exchange the Spanish greeting Hola and farewell Adiós; the small bitmap omits the accent.'),
 'french':(frame_french,'A speaker uses the French greeting Bonjour.'),
 'italian':(frame_italian,'Speakers exchange the Italian expressions Ciao and Grazie.'),
 'portuguese':(frame_portuguese,'A speaker expresses thanks in Portuguese using Obrigado.'),
 'galician':(frame_galician,'A conversation uses the Galician greeting Bo día; the small bitmap omits the accent.'),
 'romanian':(frame_romanian,'A speaker uses the Romanian greeting Bună.'),
}
