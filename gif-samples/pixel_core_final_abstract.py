"""Remaining abstract core words, designed with concrete examples."""
from generate_pixel_direct import Canvas, draw_person, draw_portrait
from pixel_core_actions import poly, line
from pixel_core_needs import thought, ball
from pixel_core_movement import progress
from pixel_core_pronouns import speech, marker
from pixel_core_revisions import backpack
from pixel_core_mental import tick
from pixel_core_descriptions import sparkle
from pixel_core_causality import rain


def frame_have(f,n):
    t=f/n;c=Canvas()
    # Compare possession and non-possession without transfer or carrying.
    draw_person(c,20,20,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    draw_person(c,60,20,shirt='G',shirt_sh='g',hair='A',girl=True,expr='neutral')
    c.rect(39,7,2,67,'N')
    backpack(c,9,47,'P','p')
    c.rect(49,47,23,27,'N');c.rect(51,49,19,23,'W')
    tick(c,12,2)
    line(c,[(53,6),(67,18)],'R',3);line(c,[(67,6),(53,18)],'R',3)
    if .25<t<.75:c.rect(5,76,30,2,'G')
    c.outline();return c


def frame_be(f,n):
    t=f/n;c=Canvas()
    # A stable state is attributed to the same person, not a transformation.
    draw_portrait(c,29,25,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='neutral')
    c.rect(49,17,12,3,'n');c.rect(49,23,12,3,'n')
    # Predicate example: the person is happy.
    poly(c,[(60,36),(73,36),(78,41),(78,54),(73,59),(60,59),(55,54),(55,41)],'Y')
    c.rect(61,42,3,3,'K');c.rect(70,42,3,3,'K')
    line(c,[(60,49),(64,53),(70,53),(74,49)],'K',2)
    if .25<t<.75:
        c.rect(49,17,12,3,'G');c.rect(49,23,12,3,'G')
    c.outline();return c


def frame_do(f,n):
    t=f/n;c=Canvas()
    # Performance of a real action: cleaning a tabletop, with visible result.
    draw_person(c,18,19,shirt='G',shirt_sh='g',hair='h',expr='happy')
    c.rect(35,47,40,6,'T');c.rect(39,53,5,20,'t');c.rect(67,53,5,20,'t')
    p=progress(t,.12,.76)
    x=round(39+25*p)
    for dx in (42,49,57,65,71):
        if dx>x+4 or t<.12:c.rect(dx,43,3,3,'n')
    line(c,[(25,38),(30,43),(x,43)],'S',5)
    c.rect(x,40,10,7,'Y')
    if t>.78:sparkle(c,64,32)
    c.outline();return c


def frame_very(f,n):
    t=f/n;c=Canvas()
    # One adjective at ordinary and intensified degrees: smile becomes exuberant.
    draw_portrait(c,20,29,shirt='P',shirt_sh='p',hair='h',expr='neutral')
    c.rect(13,51,14,7,'S');line(c,[(14,53),(19,56),(24,53)],'K',2)
    draw_portrait(c,59,29,shirt='P',shirt_sh='p',hair='h',expr='neutral')
    c.rect(47,49,24,12,'S')
    poly(c,[(48,50),(70,50),(67,58),(59,61),(51,58)],'K');c.rect(51,51,16,3,'W')
    for x in (50,63):
        c.rect(x,5,5,13,'R');c.rect(x,21,5,5,'R')
    marker(c,59,11,t) if t<.2 else None
    if .2<t<.8:sparkle(c,74,7)
    c.outline();return c


def frame_but(f,n):
    t=f/n;c=Canvas()
    # A planned ball game is followed by a contradictory condition, kept separate.
    draw_person(c,15,29,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='neutral')
    ball(c,26,52)
    thought(c,2,2,35,24)
    c.rect(15,8,9,9,'Y');c.rect(11,12,17,2,'Y');c.rect(19,4,2,17,'Y')
    if t<.35:
        poly(c,[(42,37),(65,37),(65,32),(74,41),(65,50),(65,45),(42,45)],'O')
    else:
        rain(c,44,4,t)
        # Red stop bar sits apart from the ball and the rain.
        c.rect(48,63,29,6,'R');c.rect(59,56,7,20,'R')
    c.outline();return c


def frame_for(f,n):
    t=f/n;c=Canvas()
    # A prepared object is explicitly assigned to an intended recipient.
    draw_person(c,16,24,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    draw_person(c,63,24,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    c.rect(29,48,25,21,'G');c.rect(38,48,6,21,'Y');c.rect(29,55,25,5,'Y');c.rect(27,45,29,5,'g')
    # Object and recipient share matching identifiers; no transfer occurs.
    c.rect(29,73,49,3,'G')
    poly(c,[(36,23),(59,23),(59,18),(68,27),(59,36),(59,31),(36,31)],'G')
    if .25<t<.75:sparkle(c,73,9)
    c.outline();return c

CORE_FINAL_ABSTRACT={
 'have':(frame_have,'A person with a personal bag is contrasted with a person without one; no acquisition or carrying occurs.'),
 'be':(frame_be,'An equality cue connects a person to a stable descriptive state.'),
 'do':(frame_do,'A person performs a real task and visibly completes it by cleaning a tabletop.'),
 'very':(frame_very,'An ordinary smile contrasts with an intensified joyful expression and emphasis marks.'),
 'but':(frame_but,'A planned ball game encounters contradictory rainy conditions; the interruption is separately marked.'),
 'for':(frame_for,'A prepared gift is assigned to its intended recipient through matching visual identifiers, without a transfer.'),
}
