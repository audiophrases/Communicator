"""Possession, desire, necessity and assistance: explicit semantic contrasts."""
from generate_pixel_direct import Canvas, draw_person, draw_portrait, draw_exclamation, draw_arrow_up
from pixel_core_actions import poly, line
from pixel_core_movement import parcel, progress


def thought(c,x,y,w,h):
    poly(c,[(x+5,y),(x+w-6,y),(x+w-1,y+5),(x+w-1,y+h-6),(x+w-6,y+h-1),(x+5,y+h-1),(x,y+h-6),(x,y+5)],'W')
    c.rect(x+3,y+h+3,5,4,'W');c.rect(x-2,y+h+9,3,3,'W')


def ball(c,x,y):
    poly(c,[(x+5,y),(x+15,y),(x+20,y+5),(x+20,y+15),(x+15,y+20),(x+5,y+20),(x,y+15),(x,y+5)],'R')
    poly(c,[(x+5,y+1),(x+10,y+1),(x+17,y+18),(x+13,y+20)],'Y')
    c.rect(x+3,y+4,3,5,'W')


def frame_want(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,25,24,shirt='G',shirt_sh='g',hair='A',hair_style='girl_bob',expr='polite_need',look_dx=1)
    thought(c,45,3,32,31)
    ball(c,51,8)
    # Heart beside the desired toy: preference/desire, not physical acquisition.
    if .2<=t<.8:
        poly(c,[(57,43),(60,40),(64,40),(67,43),(70,40),(74,40),(77,43),(77,47),(67,56),(57,47)],'R')
    # Hands remain clasped near chest, never touch or receive the toy.
    line(c,[(11,66),(20,58),(28,62)],'s',7)
    line(c,[(40,66),(32,58),(25,62)],'S',7)
    c.outline();return c


def frame_need(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,25,23,shirt='B',shirt_sh='b',hair='h',skin='E',skin_sh='e',expr='polite_need',look_dx=1)
    # Empty glass is an unmet basic need; the thought shows the missing water.
    poly(c,[(52,48),(72,48),(69,73),(55,73)],'W')
    poly(c,[(55,51),(69,51),(66,70),(58,70)],'N')
    c.rect(58,69,8,2,'C')
    thought(c,45,2,32,31)
    poly(c,[(61,6),(52,19),(52,24),(57,29),(65,29),(70,24),(70,19)],'B')
    c.rect(57,18,3,6,'W')
    line(c,[(40,65),(48,62),(54,62)],'E',7)
    if .20<=t<.85:
        draw_exclamation(c,72,35,'R')
    c.outline();return c


def frame_have(f,n):
    t=f/n;c=Canvas()
    # The person and their possessions share one clearly bounded personal space.
    # The possessions sit independently; no grasping, lifting or transfer.
    for x in range(5,75,8):
        c.rect(x,6,5,2,'g');c.rect(x,73,5,2,'g')
    for y in range(13,73,8):
        c.rect(5,y,2,5,'g');c.rect(73,y,2,5,'g')
    draw_person(c,24,24,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    parcel(c,43,43)
    ball(c,46,16)
    # Finger points to the possessions, which remain inside the boundary.
    line(c,[(31,41),(35,46),(40,43)],'S',5)
    if .20<=t<.75:
        for x,y in [(42,14),(67,15),(67,40)]:
            c.rect(x,y,5,1,'Y');c.rect(x+2,y-2,1,5,'Y')
    c.outline();return c


def frame_help(f,n):
    t=f/n;c=Canvas()
    # One person struggles to lift a box; another approaches and shares the load.
    p=progress(t,.18,.44)
    q=progress(t,.48,.74)
    helper_x=round(69-12*p)
    box_y=round(49-13*q)
    draw_person(c,18,20,shirt='B',shirt_sh='b',hair='h',skin='E',skin_sh='e',expr='urgent' if t<.48 else 'happy')
    draw_person(c,helper_x,20,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    # Hands visibly attach to the same load from opposite sides.
    line(c,[(24,39),(28,47),(32,box_y+10)],'e',6)
    line(c,[(24,39),(28,46),(32,box_y+9)],'E',4)
    if t>=.44:
        line(c,[(helper_x-6,39),(helper_x-10,46),(49,box_y+10)],'s',6)
        line(c,[(helper_x-6,39),(helper_x-10,45),(49,box_y+9)],'S',4)
    parcel(c,29,box_y)
    c.rect(29,box_y+16,4,4,'E')
    if t>=.44:c.rect(47,box_y+16,4,4,'S')
    if t<.44:draw_exclamation(c,17,5,'R')
    elif t>=.52:draw_arrow_up(c,34,10,shaft=10,col='G')
    c.outline();return c


CORE_NEEDS={
    'have':(frame_have,'A person and multiple stationary belongings occupy one marked personal space; no object is acquired or carried.'),
    'want':(frame_want,'A character imagines a desirable toy with a heart; the toy stays in the thought bubble and is never acquired.'),
    'need':(frame_need,'A character has an empty drinking glass and imagines the missing water, an essential unmet need.'),
    'help':(frame_help,'A struggling person is joined by a second person who helps lift the same heavy box.'),
}
