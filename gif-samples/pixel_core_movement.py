"""Core verbs of movement and possession, designed as contrast pairs."""
from generate_pixel_direct import Canvas, draw_person, draw_arrow_right, draw_arrow_left
from pixel_core_actions import poly, line, gift


def progress(t, start=.15, end=.73):
    return max(0,min(1,(t-start)/(end-start)))


def reference(c):
    # The stationary speaker is the same reference for both go and come.
    draw_person(c,17,29,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    c.rect(8,73,18,3,'P')
    # Small speech balloon identifies the speaker, not the destination.
    c.rect(4,9,24,15,'W')
    poly(c,[(13,23),(19,23),(19,28)],'W')
    for x in (9,15,21): c.rect(x,15,3,3,'p')


def walker(c,x,f,walking):
    # Rightward-facing walker; mirror for the approaching version.
    draw_person(c,x,29,shirt='G',shirt_sh='g',hair='h',skin='S',skin_sh='s',walk_phase=(1 if f%2 else -1) if walking else 0)
    c.rect(x+3,36,3,3,'K')
    c.rect(x+5,39,3,2,'S')


def frame_go(f,n):
    t=f/n; c=Canvas(); reference(c)
    x=round(38+30*progress(t))
    walker(c,x,f,.15<t<.73)
    draw_arrow_right(c,37,9,shaft=24,col='O')
    c.outline(); return c


def frame_come(f,n):
    t=f/n; c=Canvas(); reference(c)
    x=round(68-30*progress(t))
    # Draw independently and mirror the walker so it faces the speaker.
    moving=Canvas();walker(moving,79-x,f,.15<t<.73)
    c.im.alpha_composite(moving.im.transpose(0))
    draw_arrow_left(c,37,9,shaft=24,col='O')
    c.outline(); return c


def parcel(c,x,y):
    # An unwrapped object avoids making possession look like a birthday gift.
    poly(c,[(x,y+3),(x+8,y),(x+21,y+3),(x+21,y+19),(x,y+19)],'T')
    c.rect(x+16,y+5,5,14,'t')
    c.rect(x+9,y+1,4,18,'Y')
    c.rect(x+2,y+5,5,3,'W')


def owner(c):
    draw_person(c,27,11,shirt='G',shirt_sh='g',hair='A',skin='S',skin_sh='s',expr='happy',girl=True)


def frame_get(f,n):
    t=f/n;c=Canvas();owner(c)
    # Start with empty hands; acquire the parcel from the table.
    c.rect(48,52,29,5,'T');c.rect(51,57,4,16,'t');c.rect(69,57,4,16,'t')
    p=progress(t,.29,.68)
    x=round(53-25*p);y=round(31-1*p)
    if t<.29:
        h=(round(36+17*progress(t,.08,.29)),42)
    else:
        h=(x+5,y+15)
    line(c,[(33,31),(37,40),h],'s',6)
    line(c,[(33,31),(37,39),h],'S',4)
    parcel(c,x,y)
    if .29<=t<.80:draw_arrow_left(c,38,8,shaft=21,col='O')
    c.outline();return c


def frame_have(f,n):
    t=f/n;c=Canvas()
    # Larger frontal figure already holding the object throughout the loop.
    from generate_pixel_direct import draw_portrait
    draw_portrait(c,40,5,shirt='G',shirt_sh='g',hair='A',hair_style='girl_bob',expr='neutral')
    parcel(c,29,48)
    line(c,[(21,46),(22,60),(32,64)],'s',7)
    line(c,[(21,46),(22,59),(32,63)],'S',5)
    line(c,[(59,46),(58,60),(47,64)],'s',7)
    line(c,[(59,46),(58,59),(47,63)],'S',5)
    # Subtle reassuring smile, without transfer or change in ownership.
    if .25<=t<.75:
        c.rect(35,28,10,2,'S');c.rect(36,30,8,2,'K');c.set(35,29,'K');c.set(44,29,'K')
    c.outline();return c


CORE_MOVEMENT={
    'go': (frame_go,'A person moves away from the stationary speaking person, with an outward arrow.'),
    'come': (frame_come,'A person approaches the same stationary speaker, with an inward arrow.'),
    'get': (frame_get,'A person initially without a parcel reaches for it and takes possession from a table.'),
    'have': (frame_have,'A person already holds a parcel securely in both arms; ownership remains unchanged.'),
}
