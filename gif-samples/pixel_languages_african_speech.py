"""Individually composed Arabic, Darija, Amazigh and Wolof language scenes. Script verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_languages_romance import lettering,GLYPHS
from math import sin,pi


def frame_arabic(f,n):
    c=Canvas();t=f/n
    # سلام: a right-to-left Arabic greeting, with connected letter forms.
    c.rect(6,7,68,31,'W');c.rect(6,7,68,4,'G')
    line(c,[(67,22),(67,27),(63,29),(60,26),(60,22),(60,27),(56,29),(53,26),(53,22),(53,27),(48,29),(43,29)],'D',2)
    line(c,[(43,29),(43,15),(36,24),(36,15),(43,29),(31,29)],'D',2)
    line(c,[(24,24),(30,24),(32,28),(28,31),(23,29),(24,24),(24,32),(20,34),(14,33)],'D',2)
    poly(c,[(20,38),(33,38),(26,45)],'W');c.rect(10,45,20,18,'E');c.rect(10,45,20,5,'h');c.rect(7,63,26,11,'B');c.rect(51,46,19,17,'S');c.rect(51,46,19,5,'H');c.rect(48,63,25,11,'P');d=round(4*sin(t*2*pi));line(c,[(31,66),(38,57),(42,49+d)],'E',4);c.outline();return c


def frame_darija(f,n):
    c=Canvas();t=f/n
    # LABAS? is a common Moroccan Darija conversational expression in Latin transliteration.
    c.rect(6,7,68,25,'W');lettering(c,15,14,'LABAS',s=2);line(c,[(59,15),(63,13),(67,15),(67,19),(63,22)],'D',2);c.rect(62,25,2,2,'D');poly(c,[(16,32),(29,32),(22,40)],'W');c.rect(12,40,18,19,'S');c.rect(12,40,18,6,'H');c.rect(9,59,24,15,'P');c.rect(52,43,17,17,'E');c.rect(52,43,17,5,'h');c.rect(49,60,23,14,'G');d=round(3*sin(t*2*pi));line(c,[(49,63),(41,55),(40+d,44)],'E',4);line(c,[(56,54),(60,56),(64,54)],'H',1);c.outline();return c


def frame_amazigh(f,n):
    c=Canvas();t=f/n
    # Tifinagh ⴰⵣⵓⵍ (azul, hello) accompanies a friendly interaction.
    c.rect(6,7,68,31,'W');c.rect(6,7,68,4,'B')
    line(c,[(12,29),(19,15),(26,29)],'D',2);line(c,[(19,15),(19,29)],'D',2)
    line(c,[(29,15),(35,21),(41,15)],'D',2);line(c,[(29,29),(35,23),(41,29)],'D',2);line(c,[(35,14),(35,30)],'D',2)
    line(c,[(45,15),(45,27),(49,30),(53,27),(53,15)],'D',2)
    line(c,[(59,15),(59,29),(69,29)],'D',2)
    poly(c,[(47,38),(60,38),(54,45)],'W');c.rect(12,44,18,19,'E');c.rect(12,44,18,6,'h');c.rect(9,63,24,11,'G');c.rect(50,45,20,18,'S');c.rect(50,45,20,5,'A');c.rect(47,63,26,11,'B');d=round(4*sin(t*2*pi));line(c,[(48,65),(40,55),(39+d,45)],'S',4);c.outline();return c


def frame_wolof(f,n):
    c=Canvas();t=f/n
    # Nanga def? is a familiar Wolof greeting asking how someone is.
    c.rect(5,6,70,34,'W');lettering(c,20,10,'NANGA',s=2);lettering(c,22,25,'DEF',s=2);line(c,[(49,25),(53,23),(57,25),(57,29),(53,32)],'D',2);c.rect(52,35,2,2,'D');poly(c,[(19,40),(31,40),(25,47)],'W');c.rect(11,47,19,16,'E');c.rect(11,47,19,5,'h');c.rect(8,63,25,11,'P');c.rect(51,45,19,18,'E');c.rect(51,45,19,5,'H');c.rect(48,63,25,11,'G');d=round(3*sin(t*2*pi));line(c,[(31,65),(38,57),(41,48+d)],'E',4);c.outline();return c

LANGUAGES_AFRICAN_SPEECH={
 'arabic':(frame_arabic,'An Arabic conversation includes a provisional hand-drawn سلام greeting.'),
 'darija':(frame_darija,'A Moroccan Darija conversation uses Labas? in Latin transliteration.'),
 'amazigh':(frame_amazigh,'A conversation includes a provisional Tifinagh approximation of the greeting ⴰⵣⵓⵍ.'),
 'wolof':(frame_wolof,'A Wolof conversation uses the greeting Nanga def? in Latin orthography.'),
}
