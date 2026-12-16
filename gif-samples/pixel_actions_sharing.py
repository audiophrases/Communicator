"""Sharing, borrowing and lending, with explicit temporary ownership cues."""
from generate_pixel_direct import Canvas,draw_person
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_commerce import apple


def book(c,x,y):
    c.rect(x,y,18,23,'B');c.rect(x+3,y+3,12,17,'W');c.rect(x+2,y,3,23,'b')
    for yy in (5,9,13):c.rect(x+7,y+yy,6,2,'N')


def arrow(c,x,y,right=True,col='O'):
    if right:pts=[(x,y),(x+18,y),(x+18,y-4),(x+26,y+4),(x+18,y+12),(x+18,y+8),(x,y+8)]
    else:pts=[(x+26,y),(x+8,y),(x+8,y-4),(x,y+4),(x+8,y+12),(x+8,y+8),(x+26,y+8)]
    poly(c,pts,col)


def frame_share(f,n):
    t=f/n;c=Canvas()
    draw_person(c,17,27,shirt='P',shirt_sh='p',hair='H',expr='happy')
    draw_person(c,63,27,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    # Two equal portions move from a common plate to both participants.
    poly(c,[(24,47),(56,47),(62,52),(56,58),(24,58),(18,52)],'W')
    p=progress(t,.1,.76)
    for s in (-1,1):
        x=round(40+s*(8+13*p));y=round(43+7*p)
        poly(c,[(x-7,y+5),(x,y-8),(x+7,y+5)],'Y')
        c.rect(x-6,y+4,13,3,'T');c.rect(x-2,y-2,3,3,'R')
    arrow(c,5,8,False,'G');arrow(c,49,8,True,'G')
    if t>.76:
        line(c,[(13,21),(17,17),(21,21)],'O',2)
        line(c,[(59,21),(63,17),(67,21)],'O',2)
    c.outline();return c


def frame_borrow(f,n):
    t=f/n;c=Canvas()
    # Borrower approaches a library counter and receives a book temporarily.
    draw_person(c,17,29,shirt='P',shirt_sh='p',hair='H',expr='happy')
    c.rect(49,31,26,38,'T');c.rect(51,33,22,32,'t')
    for i,col in enumerate(('R','G','Y')):c.rect(53+i*6,35,5,15,col)
    c.rect(49,51,26,4,'T')
    p=progress(t,.1,.42);q=progress(t,.66,.9)
    x=round(54-30*p+30*q);y=round(51-7*p+7*q)
    book(c,x,y)
    arrow(c,27,7,False,'O')
    if t>.55:arrow(c,27,21,True,'G')
    c.outline();return c


def frame_lend(f,n):
    t=f/n;c=Canvas()
    # Lender provides a personal book and expects it back.
    draw_person(c,17,29,shirt='G',shirt_sh='g',hair='H',expr='happy')
    draw_person(c,64,29,shirt='P',shirt_sh='p',hair='A',girl=True,expr='happy')
    p=progress(t,.1,.45);q=progress(t,.68,.9)
    x=round(13+39*p-39*q);y=50
    # Persistent owner marker identifies the lender on the left.
    c.rect(3,27,27,47,'G');c.rect(6,30,21,41,'W')
    draw_person(c,17,29,shirt='G',shirt_sh='g',hair='H',expr='happy')
    poly(c,[(13,6),(21,6),(21,15),(26,15),(17,24),(8,15),(13,15)],'G')
    book(c,x,y)
    if t<.58:arrow(c,43,9,True,'O')
    else:arrow(c,43,9,False,'O')
    c.outline();return c


ACTION_SHARING={
 'share':(frame_share,'Two people receive equal portions of food from a common plate.'),
 'borrow':(frame_borrow,'A borrower takes a book from a library shelf and later returns it.'),
 'lend':(frame_lend,'A lender provides a personal book to another person, who later returns it.'),
}
