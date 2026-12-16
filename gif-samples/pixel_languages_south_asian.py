"""Individually composed South Asian language illustrations. Script verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_hindi(f,n):
    c=Canvas();t=f/n
    # Devanagari नमस्ते (namaste) accompanies a respectful greeting.
    c.rect(5,6,70,30,'W');line(c,[(10,15),(69,15)],'D',2)
    # न
    line(c,[(12,16),(12,23),(17,26),(21,22),(21,16),(21,30)],'D',2)
    # म
    line(c,[(26,16),(26,26),(31,26),(31,20),(35,20),(35,30)],'D',2)
    # स् + ते
    line(c,[(40,16),(44,21),(40,25),(46,28),(49,24),(49,16)],'D',2)
    line(c,[(53,16),(53,24),(60,24),(64,20),(64,30)],'D',2);line(c,[(58,7),(64,11),(64,15)],'D',2)
    poly(c,[(32,36),(45,36),(39,44)],'W');c.rect(29,44,22,18,'E');c.rect(29,44,22,5,'h');c.rect(25,62,30,12,'G');d=round(2*sin(t*2*pi));line(c,[(28,65),(32,70),(39,57+d)],'E',4);line(c,[(52,65),(48,70),(41,57+d)],'E',4);c.outline();return c


def frame_bengali(f,n):
    c=Canvas();t=f/n
    # Bengali বাংলা (Bangla) is the written cue in a language-learning interaction.
    c.rect(6,7,68,31,'W');line(c,[(13,16),(67,16)],'D',2)
    # বা
    line(c,[(17,16),(13,23),(18,28),(25,23),(20,19),(17,23),(25,28),(25,16)],'D',2);line(c,[(30,16),(30,30)],'D',2)
    # ং
    line(c,[(36,22),(40,19),(44,22),(40,26),(36,22)],'D',2);line(c,[(43,26),(45,30),(40,32)],'D',1)
    # লা
    line(c,[(50,16),(50,22),(55,26),(59,23),(59,17),(59,29)],'D',2);line(c,[(65,16),(65,30)],'D',2)
    poly(c,[(18,38),(30,38),(24,44)],'W');c.rect(12,44,19,17,'S');c.rect(12,44,19,5,'H');c.rect(9,61,25,13,'P');c.rect(52,45,17,17,'E');c.rect(52,45,17,5,'h');c.rect(49,62,23,12,'B');d=round(3*sin(t*2*pi));line(c,[(32,64),(40,55),(43,46+d)],'S',4);c.outline();return c


def frame_punjabi(f,n):
    c=Canvas();t=f/n
    # Punjabi is represented by its Gurmukhi written-language tradition.
    c.rect(5,6,70,34,'W');line(c,[(10,15),(70,15)],'D',2)
    # ਪੰਜਾਬੀ: individually constructed glyph approximation.
    line(c,[(12,16),(12,26),(20,26),(20,16),(20,30)],'D',2);c.rect(15,9,3,3,'D')
    line(c,[(26,16),(26,23),(31,28),(35,23),(35,16),(30,16)],'D',2);line(c,[(40,16),(40,30)],'D',2)
    line(c,[(47,16),(47,26),(54,26),(54,16),(49,20),(54,23)],'D',2);line(c,[(60,16),(60,29)],'D',2);line(c,[(60,15),(60,10),(65,7),(68,11),(65,15)],'D',1)
    c.rect(10,45,19,18,'E');c.rect(10,45,19,5,'h');c.rect(7,63,25,11,'G');c.rect(50,45,19,18,'S');c.rect(50,45,19,5,'H');c.rect(47,63,25,11,'P');poly(c,[(49,40),(61,40),(55,46)],'W');d=round(4*sin(t*2*pi));line(c,[(48,65),(40,57),(38,49+d)],'S',4);c.outline();return c


def frame_urdu(f,n):
    c=Canvas();t=f/n
    # اردو (Urdu) uses a right-to-left Perso-Arabic script cue.
    c.rect(6,7,68,31,'W');line(c,[(64,13),(64,29)],'D',2)
    # ر
    line(c,[(54,21),(54,27),(50,31),(46,32)],'D',2)
    # د
    line(c,[(40,18),(43,23),(43,27),(34,27)],'D',2)
    # و
    line(c,[(22,21),(28,21),(30,25),(27,28),(22,28),(21,24),(25,22),(30,25),(28,31),(21,33)],'D',2)
    poly(c,[(48,38),(61,38),(55,45)],'W');c.rect(12,43,19,19,'S');c.rect(12,43,19,6,'A');c.rect(9,62,25,12,'B');c.rect(51,45,19,18,'E');c.rect(51,45,19,5,'h');c.rect(48,63,25,11,'G');d=round(3*sin(t*2*pi));line(c,[(48,65),(40,55),(41+d,46)],'E',4);c.outline();return c

LANGUAGES_SOUTH_ASIAN={
 'hindi':(frame_hindi,'A respectful greeting accompanies a hand-drawn Devanagari approximation of नमस्ते.'),
 'bengali':(frame_bengali,'A conversation includes a hand-drawn Bengali-script approximation of বাংলা.'),
 'punjabi':(frame_punjabi,'A conversation includes a Gurmukhi approximation of ਪੰਜਾਬੀ; this represents one of Punjabi’s writing traditions.'),
 'urdu':(frame_urdu,'A conversation includes a hand-drawn right-to-left script approximation of اردو.'),
}
