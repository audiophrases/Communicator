"""Personal pronouns use consistent speaker, addressee and third-person roles."""
from generate_pixel_direct import Canvas, draw_person, draw_portrait
from pixel_core_actions import poly, line


def marker(c,x,y,t):
    dy=2 if .25<t<.75 else 0;y+=dy
    poly(c,[(x-3,y),(x+3,y),(x+3,y+7),(x+7,y+7),(x,y+15),(x-7,y+7),(x-3,y+7)],'O')


def speech(c,x,y):
    c.rect(x,y,21,13,'W')
    poly(c,[(x+6,y+12),(x+12,y+12),(x+9,y+17)],'W')
    for dx in (4,9,14):c.rect(x+dx,y+4,3,3,'p')


def person(c,x,y,role):
    if role=='speaker':draw_person(c,x,y,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    elif role=='listener':draw_person(c,x,y,shirt='G',shirt_sh='g',hair='h',expr='happy')
    elif role=='he':draw_person(c,x,y,shirt='B',shirt_sh='b',hair='h',skin='E',skin_sh='e',expr='neutral')
    else:draw_person(c,x,y,shirt='R',shirt_sh='r',hair='A',girl=True,expr='neutral')


def frame_i(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,40,18,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    # The speaking character points to their own chest.
    x=round(40+8*max(0,1-t*4))
    line(c,[(58,69),(56,60),(x,58)],'e',8)
    line(c,[(58,69),(56,60),(x,58)],'E',6)
    c.rect(x-4,56,8,4,'E')
    speech(c,4,3)
    c.outline();return c


def frame_you(f,n):
    t=f/n;c=Canvas();person(c,17,29,'speaker');person(c,62,29,'listener')
    speech(c,5,4)
    x=round(39+11*max(0,min(1,(t-.15)/.4)))
    line(c,[(23,48),(31,44),(x,44)],'e',6)
    line(c,[(23,48),(31,44),(x,44)],'E',4)
    c.rect(x,42,6,3,'E');marker(c,62,8,t)
    c.outline();return c


def third(f,n,female):
    t=f/n;c=Canvas()
    # A muted speaker remains separate from the highlighted third person.
    person(c,13,31,'speaker');speech(c,2,7)
    person(c,56,23,'she' if female else 'he')
    marker(c,56,2,t)
    c.rect(43,72,26,3,'R' if female else 'B')
    c.outline();return c


def frame_he(f,n):return third(f,n,False)
def frame_she(f,n):return third(f,n,True)


def plural(f,n,inclusive):
    t=f/n;c=Canvas()
    person(c,13,29,'speaker');speech(c,2,3)
    person(c,40,29,'listener');person(c,66,29,'she')
    # The group boundary explicitly includes or excludes the speaker.
    left=2 if inclusive else 28
    col='P' if inclusive else 'B'
    for x in range(left,78,7):c.rect(x,73,min(5,79-x),3,col)
    for x in (left,77):
        c.rect(x,61,3,15,col)
        if .25<t<.75:c.rect(x,55,3,5,col)
    c.outline();return c


def frame_we(f,n):return plural(f,n,True)
def frame_they(f,n):return plural(f,n,False)


CORE_PRONOUNS={
 'i':(frame_i,'A speaking person points to their own chest, identifying themself.'),
 'you':(frame_you,'The marked speaker points towards the directly addressed listener.'),
 'he':(frame_he,'The speaker refers to a separate male third-person character.'),
 'she':(frame_she,'The speaker refers to a separate female third-person character.'),
 'we':(frame_we,'A marked group includes the speaking person and two other people.'),
 'they':(frame_they,'A marked group of two other people excludes the speaking person.'),
}
