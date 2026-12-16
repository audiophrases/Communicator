"""Knowledge, comprehension, recollection and apology: concrete contrasts."""
from generate_pixel_direct import Canvas, draw_person, draw_portrait, draw_arrow_right
from pixel_core_actions import poly, line
from pixel_core_questions import question, bubble
from pixel_core_needs import thought, ball
from pixel_core_mental import tick
from pixel_core_movement import progress


def digit(c,x,y,value,scale=3,col='K'):
    glyphs={2:['111','001','111','100','111'],4:['101','101','111','001','001']}
    for yy,row in enumerate(glyphs[value]):
        for xx,v in enumerate(row):
            if v=='1':c.rect(x+xx*scale,y+yy*scale,scale,scale,col)


def frame_know(f,n):
    t=f/n;c=Canvas()
    draw_person(c,17,30,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    # The answer is available immediately, rather than discovered through effort.
    c.rect(35,5,43,30,'W')
    digit(c,39,12,2,2);c.rect(47,15,7,2,'K');c.rect(50,12,2,8,'K');digit(c,57,12,2,2)
    c.rect(65,15,9,2,'K');c.rect(65,19,9,2,'K')
    bubble(c,39,40,35,29);digit(c,49,46,4,3,'B')
    if .2<t<.8:line(c,[(63,57),(66,60),(73,49)],'g',3)
    c.outline();return c


def puzzle_piece(c,x,y,col,shape):
    if shape==0:
        poly(c,[(x,y),(x+18,y),(x+18,y+6),(x+23,y+6),(x+23,y+12),(x+18,y+12),(x+18,y+19),(x,y+19)],col)
    else:
        poly(c,[(x,y),(x+19,y),(x+19,y+19),(x,y+19),(x,y+13),(x+5,y+13),(x+5,y+5),(x,y+5)],col)


def frame_understand(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,25,26,shirt='B',shirt_sh='b',hair='h',expr='puzzled' if t<.55 else 'happy')
    thought(c,43,3,35,35)
    # A missing relationship becomes clear as the pieces fit together.
    p=progress(t,.2,.6)
    puzzle_piece(c,47,10,'B',0)
    # Small complementary piece approaches the first one from below.
    x=round(54+8*p);y=round(21-11*p)
    poly(c,[(x,y),(x+11,y),(x+11,y+19),(x,y+19),(x,y+13),(x+5,y+13),(x+5,y+5),(x,y+5)],'G')
    if t<.2:question(c,64,43,2,'P')
    if t>.6:line(c,[(58,50),(62,55),(74,43)],'g',4)
    c.outline();return c


def memory_picture(c,x,y):
    c.rect(x,y,30,25,'W');c.rect(x+2,y+2,26,21,'C')
    poly(c,[(x+4,y+12),(x+14,y+3),(x+24,y+12)],'R')
    c.rect(x+7,y+12,14,9,'T');c.rect(x+12,y+15,5,6,'t')


def frame_remember(f,n):
    t=f/n;c=Canvas()
    # Show a past event first, then its recollection inside the person's mind.
    draw_portrait(c,25,28,shirt='P',shirt_sh='p',hair='A',hair_style='girl_bob',expr='neutral')
    if t<.35:
        memory_picture(c,46,7)
        c.rect(46,36,30,2,'n')
    elif t<.45:
        thought(c,43,2,35,34)
    else:
        thought(c,43,2,35,34);memory_picture(c,46,6)
        # Curved return arrow: retrieve the previously seen image from memory.
        line(c,[(53,59),(65,59),(72,52),(72,43),(64,39)],'O',4)
        poly(c,[(57,40),(67,32),(67,44)],'O')
    c.outline();return c


def broken_ball(c,x,y):
    poly(c,[(x,y+5),(x+7,y),(x+13,y),(x+9,y+8),(x+14,y+13),(x+7,y+20),(x,y+15)],'R')
    poly(c,[(x+17,y),(x+25,y+5),(x+25,y+15),(x+18,y+20),(x+13,y+20),(x+19,y+12),(x+14,y+7)],'R')
    c.rect(x+3,y+5,3,4,'Y');c.rect(x+21,y+7,2,5,'Y')


def frame_sorry(f,n):
    t=f/n;c=Canvas()
    draw_person(c,17,29,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='neutral')
    draw_person(c,64,29,shirt='G',shirt_sh='g',hair='A',girl=True,expr='neutral' if t<.65 else 'happy')
    broken_ball(c,28,53)
    # The speaker acknowledges harm to another person's toy, then offers reconciliation.
    if t<.25:
        c.rect(14,7,5,11,'R');c.rect(14,21,5,5,'R')
    else:
        bubble(c,3,3,45,24)
        poly(c,[(13,12),(17,8),(21,8),(25,12),(29,8),(33,8),(37,12),(37,16),(25,25),(13,16)],'R')
        line(c,[(25,11),(22,15),(27,19),(24,24)],'W',2)
        line(c,[(23,48),(30,45),(34,48)],'E',5)
        if t>=.65:line(c,[(58,48),(50,45),(46,48)],'S',5)
    c.outline();return c

CORE_RECOLLECTION={
 'know':(frame_know,'A speaker already knows the correct answer to a familiar arithmetic question.'),
 'understand':(frame_understand,'Previously separate puzzle pieces fit together inside a thought bubble and the person recognises the relationship.'),
 'remember':(frame_remember,'A previously seen house picture disappears and returns inside a thought bubble, representing recollection.'),
 'sorry':(frame_sorry,'A person acknowledges another person’s broken toy with an apologetic speech bubble and a reconciliation gesture.'),
}
