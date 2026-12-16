"""Core responses and negation: distinct affirmative, negative and polite signals."""
from generate_pixel_direct import Canvas, draw_portrait
from pixel_core_actions import poly, line, apple
from pixel_core_needs import ball
from pixel_core_mental import tick
from pixel_core_questions import bubble, question


def cross(c,x,y,size=17):
    line(c,[(x,y),(x+size,y+size)],'R',5)
    line(c,[(x+size,y),(x,y+size)],'R',5)


def frame_yes(f,n):
    t=f/n;c=Canvas()
    # Vertical head movement, unlike a thumbs-up evaluation.
    y=14+round(5*(1-abs(2*((t*2)%1)-1))) if .12<t<.8 else 14
    draw_portrait(c,29,y,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    bubble(c,51,3,27,30);tick(c,55,9)
    if .12<t<.8:
        poly(c,[(7,6),(10,6),(10,15),(14,15),(8,22),(2,15),(6,15)],'O')
    c.outline();return c


def frame_no(f,n):
    t=f/n;c=Canvas()
    # Horizontal head movement, unlike a thumbs-down evaluation.
    x=29+round(4*(1-abs(2*((t*3)%1)-1))* (1 if int(t*6)%2==0 else -1)) if .12<t<.8 else 29
    draw_portrait(c,x,14,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='neutral')
    bubble(c,51,3,27,30);cross(c,57,9,13)
    if .12<t<.8:
        poly(c,[(8,5),(16,5),(16,2),(22,7),(16,12),(16,9),(8,9),(8,12),(2,7),(8,2)],'O')
    c.outline();return c


def frame_not(f,n):
    t=f/n;c=Canvas()
    # A specific object is negated rather than a speaker refusing a question.
    apple(c,27,26)
    # Large diagonal prohibition symbol remains readable in every frame.
    poly(c,[(24,5),(55,5),(74,24),(74,55),(55,74),(24,74),(5,55),(5,24)],'R')
    # Restore a transparent centre by drawing the ring on a separate layer.
    ring=Canvas()
    poly(ring,[(24,5),(55,5),(74,24),(74,55),(55,74),(24,74),(5,55),(5,24)],'R')
    from PIL import ImageDraw
    ImageDraw.Draw(ring.im).polygon([(28,13),(51,13),(66,28),(66,51),(51,66),(28,66),(13,51),(13,28)],fill=(0,0,0,0))
    c=Canvas();apple(c,30,30);c.im.alpha_composite(ring.im)
    line(c,[(15,15),(65,65)],'R',8 if .25<t<.75 else 6)
    c.outline();return c


def frame_please(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,30,18,shirt='P',shirt_sh='p',hair='A',hair_style='girl_bob',expr='polite_need')
    # Connected palms together, in the context of a request to another person.
    y=round(58-4*max(0,1-abs(t-.5)*3))
    line(c,[(12,68),(19,y+6),(29,y)],'s',7)
    line(c,[(48,68),(40,y+6),(31,y)],'S',7)
    c.rect(27,y-8,5,13,'S');c.rect(32,y-8,4,13,'s')
    bubble(c,48,2,30,32);ball(c,53,7)
    c.outline();return c


CORE_RESPONSES={
 'yes':(frame_yes,'The speaker nods vertically, with an affirmative check mark in a speech bubble.'),
 'no':(frame_no,'The speaker shakes their head horizontally, with a negative cross in a speech bubble.'),
 'not':(frame_not,'A recognizable object is negated by a large prohibition ring and diagonal slash.'),
 'please':(frame_please,'A character makes a polite request for an object, with clasped hands and a speech bubble.'),
}
