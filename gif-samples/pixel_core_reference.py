"""Demonstratives and possessive reference with consistent spatial cues."""
from generate_pixel_direct import Canvas, draw_person, draw_portrait
from pixel_core_actions import poly, line
from pixel_core_pronouns import speech, marker
from pixel_core_needs import ball


def reference_object(c,x,y):
    ball(c,x,y)


def frame_it(f,n):
    t=f/n;c=Canvas()
    draw_person(c,16,29,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    speech(c,4,3)
    reference_object(c,48,42)
    marker(c,58,14,t)
    c.rect(43,67,30,3,'n')
    c.outline();return c


def demonstrative(f,n,near):
    t=f/n;c=Canvas()
    draw_person(c,13,27,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    speech(c,3,3)
    # Identical objects at different distances from the speaker.
    reference_object(c,29,48)
    reference_object(c,57,48)
    c.rect(24,72,54,2,'n')
    marker(c,39 if near else 67,22,t)
    # A short pointing gesture remains anatomically plausible.
    line(c,[(19,46),(25,42),(31,42)],'e',6)
    line(c,[(19,46),(25,42),(31,42)],'E',4)
    if not near:
        for x in (36,43,50,57):c.rect(x,40,4,2,'O')
    c.outline();return c


def frame_this(f,n):return demonstrative(f,n,True)
def frame_that(f,n):return demonstrative(f,n,False)


def frame_my(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,29,13,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='neutral')
    speech(c,2,2)
    # The speaker identifies their own personal object against their chest.
    c.rect(41,49,26,24,'T');c.rect(44,52,20,18,'t')
    c.rect(48,55,12,10,'W')
    c.rect(52,57,4,3,'P');c.rect(50,60,8,3,'P')
    line(c,[(12,61),(19,55),(31,53)],'e',7)
    line(c,[(12,61),(19,55),(31,53)],'E',5)
    marker(c,55,27,t)
    c.outline();return c


CORE_REFERENCE={
 'it':(frame_it,'The speaker refers to a highlighted non-person object, contrasting with he and she.'),
 'this':(frame_this,'The speaker indicates the nearer of two identical objects.'),
 'that':(frame_that,'The speaker indicates the farther of two identical objects, using a dotted direction cue.'),
 'my':(frame_my,'The speaker points to themself while a personal object with their identifying colour is highlighted.'),
}
