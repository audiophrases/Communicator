"""Mental and communicative core verbs, with distinct visual conventions."""
from generate_pixel_direct import Canvas, draw_portrait, draw_person
from pixel_core_actions import poly, line, apple
from pixel_core_needs import thought, ball


def heart(c,x,y):
    poly(c,[(x,y+4),(x+3,y),(x+7,y),(x+11,y+4),(x+15,y),(x+19,y),(x+22,y+4),(x+22,y+9),(x+11,y+20),(x,y+9)],'R')
    c.rect(x+3,y+4,3,3,'M')


def tick(c,x,y):
    line(c,[(x,y+8),(x+6,y+14),(x+17,y)],'g',5)


def smile(c,cx,hy,skin):
    c.rect(cx-7,hy+22,14,7,skin)
    line(c,[(cx-6,hy+23),(cx-4,hy+26),(cx+4,hy+26),(cx+6,hy+23)],'K',2)


def frame_like(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,25,11,shirt='B',shirt_sh='b',hair='h',skin='E',skin_sh='e',expr='neutral',look_dx=1)
    # The object is real and present, unlike the imagined object in want.
    ball(c,54,46)
    smile(c,25,11,'E')
    if .18<=t<.82: heart(c,53,10)
    else: heart(c,55,12)
    c.outline();return c


def gear(c,x,y,r,colour,phase):
    # Square-toothed cog at logical pixel resolution.
    poly(c,[(x-r,y-r//2),(x-r//2,y-r),(x+r//2,y-r),(x+r,y-r//2),(x+r,y+r//2),(x+r//2,y+r),(x-r//2,y+r),(x-r,y+r//2)],colour)
    if phase:
        for dx,dy in [(-r-1,-r-1),(r-3,-r-1),(-r-1,r-3),(r-3,r-3)]:c.rect(x+dx,y+dy,4,4,colour)
    else:
        c.rect(x-2,y-r-3,5,4,colour);c.rect(x-2,y+r,5,4,colour)
        c.rect(x-r-3,y-2,4,5,colour);c.rect(x+r,y-2,4,5,colour)
    c.rect(x-2,y-2,5,5,'W')


def frame_think(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,25,24,shirt='P',shirt_sh='p',hair='A',hair_style='girl_bob',expr='puzzled')
    # Thought bubble contains two working gears rather than an object of desire.
    thought(c,43,3,35,34)
    gear(c,54,14,6,'n',f//3%2)
    gear(c,66,25,7,'B',1-f//3%2)
    # A hand rests on the chin; no outcome or answer is shown.
    line(c,[(10,69),(21,60),(25,49)],'s',7)
    line(c,[(11,67),(21,59),(25,49)],'S',5)
    c.outline();return c


def frame_say(f,n):
    t=f/n;c=Canvas()
    from pixel_core_actions import profile
    profile(c,shirt='P',shirt_shadow='p',mouth_open=.15<=t<.75 and f%4<3)
    # One utterance travels from the mouth into a speech bubble; not a thought.
    poly(c,[(50,7),(73,7),(77,11),(77,37),(72,41),(57,41),(47,35),(50,29),(47,12)],'W')
    if t<.24:
        c.rect(57,22,4,4,'p')
    elif t<.42:
        for x in (54,61):c.rect(x,22,4,4,'p')
    else:
        for x in (54,61,68):c.rect(x,22,4,4,'p')
    c.outline();return c


def frame_can(f,n):
    t=f/n;c=Canvas()
    # Ability is demonstrated by successful completion of a physical challenge.
    # A low hurdle is cleared; a persistent tick identifies success/capability.
    p=max(0,min(1,(t-.15)/.60))
    x=round(14+51*p)
    jump=round(21*4*p*(1-p))
    c.rect(35,47,5,24,'T');c.rect(47,47,5,24,'T');c.rect(34,47,19,5,'R')
    draw_person(c,x,29-jump,shirt='G',shirt_sh='g',hair='H',expr='happy',walk_phase=(1 if f%2 else -1) if p not in (0,1) else 0)
    c.rect(5,73,70,2,'n')
    if t>=.72:tick(c,53,6)
    c.outline();return c


CORE_MENTAL={
    'like':(frame_like,'A person smiles at a real, present toy; a heart shows positive preference rather than imagined desire.'),
    'think':(frame_think,'A person touches their chin while two gears turn inside a thought bubble, representing ongoing mental activity.'),
    'say':(frame_say,'A single speaker produces one utterance, shown emerging from the mouth into a speech bubble.'),
    'can':(frame_can,'A person demonstrates ability by successfully clearing a low hurdle; a check mark identifies successful capability.'),
}
