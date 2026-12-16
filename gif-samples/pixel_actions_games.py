"""Play as a shared recreational activity, rather than a single sporting action."""
from generate_pixel_direct import Canvas,draw_person
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def frame_play(f,n):
    t=f/n;c=Canvas()
    draw_person(c,17,19,shirt='P',shirt_sh='p',hair='H',expr='happy')
    draw_person(c,63,19,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    # Shared tabletop game with distinct coloured pieces and an alternating turn.
    c.rect(23,47,34,6,'T');c.rect(25,53,4,19,'t');c.rect(51,53,4,19,'t')
    poly(c,[(23,46),(30,35),(50,35),(57,46)],'W')
    for i in range(3):
        x=30+i*8;line(c,[(x,36),(x-3,46)],'N',1)
    line(c,[(27,40),(54,40)],'N',1)
    p=progress(t,.08,.42);q=progress(t,.55,.88)
    a=round(30+9*p);b=round(49-8*q)
    c.rect(a-2,40,5,5,'R');c.rect(a-1,36,3,5,'R')
    c.rect(b-2,34,5,5,'B');c.rect(b-1,30,3,5,'B')
    if t<.48:
        line(c,[(24,35),(27,40),(a,37)],'E',5)
    else:
        line(c,[(56,35),(53,30),(b,31)],'S',5)
    # Dice identifies the activity as a game, not a meal or schoolwork.
    c.rect(34,7,13,13,'W');c.rect(36,9,3,3,'K');c.rect(42,15,3,3,'K')
    if .45<t<.55 or t>.9:
        line(c,[(7,8),(10,4),(13,8)],'O',2)
        line(c,[(67,8),(70,4),(73,8)],'O',2)
    c.outline();return c


ACTION_GAMES={'play':(frame_play,'Two people take alternating turns moving pieces in a shared tabletop game, identified by dice.')}
