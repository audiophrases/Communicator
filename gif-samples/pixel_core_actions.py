"""Core action storyboards, drawn on the shared 80px grid.

Every action has a specific prop, posture and state transition. The primitives
are reusable, but scenes are never selected by grammatical category.
"""
from PIL import ImageDraw
from generate_pixel_direct import Canvas, PAL, draw_person, draw_arrow_right


def poly(c, points, colour):
    ImageDraw.Draw(c.im).polygon(points, fill=PAL[colour])


def line(c, points, colour, width=1):
    ImageDraw.Draw(c.im).line(points, fill=PAL[colour], width=width)


def profile(c, *, skin='S', shadow='s', hair='H', shirt='G', shirt_shadow='g', mouth_open=False):
    # Right-facing face; visible nose, eye, mouth and connected upper body.
    poly(c, [(11,42),(19,37),(31,38),(40,47),(43,72),(7,72),(8,52)], shirt)
    poly(c, [(29,42),(39,47),(43,72),(33,72)], shirt_shadow)
    c.rect(8,68,35,4,shirt_shadow)
    c.rect(20,33,12,10,shadow)
    poly(c, [(12,9),(20,5),(33,5),(40,11),(42,23),(47,26),(47,30),(42,30),(42,36),(35,40),(20,39),(12,32),(9,20)], skin)
    poly(c, [(12,9),(20,5),(33,5),(40,11),(40,16),(34,15),(29,12),(24,17),(15,18),(15,31),(10,32),(8,21)], hair)
    c.rect(14,22,6,9,shadow)
    c.rect(15,23,4,5,skin)
    c.rect(31,19,8,2,'K')
    c.rect(32,23,7,5,'W')
    c.rect(36,23,3,5,'K')
    c.rect(37,23,1,1,'W')
    c.rect(42,27,4,2,shadow)
    if mouth_open:
        c.rect(37,32,8,5,'K')
        c.rect(38,34,6,2,'M')
    else:
        c.rect(37,33,7,2,'K')
    c.rect(27,39,7,2,shadow)


def arm(c, hand, *, skin='S', shadow='s', shirt='G', shirt_shadow='g'):
    hx,hy=hand
    # Bent elbow with sleeve, forearm, then hand; never detached from torso.
    elbow=(43,60)
    line(c,[(30,48),elbow],shirt_shadow,12)
    line(c,[(29,46),(40,57)],shirt,8)
    line(c,[elbow,(hx,hy)],shadow,9)
    line(c,[(42,57),(hx,hy-1)],skin,6)
    c.rect(hx-4,hy-3,9,7,skin)
    c.rect(hx-3,hy+2,7,2,shadow)


def apple(c, x,y, bitten=False):
    c.rect(x+6,y-4,3,5,'t')
    c.rect(x+9,y-4,6,3,'G')
    poly(c,[(x+3,y),(x+12,y),(x+16,y+4),(x+16,y+12),(x+12,y+16),(x+4,y+16),(x,y+12),(x,y+4)],'R')
    c.rect(x+3,y+12,10,3,'r')
    c.rect(x+3,y+3,3,5,'M')
    if bitten:
        # A visible pale flesh crescent, with a transparent bite at the left edge.
        poly(c,[(x,y+3),(x+6,y+3),(x+9,y+7),(x+6,y+11),(x,y+11)],'W')
        ImageDraw.Draw(c.im).rectangle((x,y+5,x+4,y+9),fill=(0,0,0,0))


def movement(t, start, end):
    if t<.16:return start
    if t<.42:
        p=(t-.16)/.26
    elif t<.62:return end
    elif t<.83:p=1-(t-.62)/.21
    else:return start
    return tuple(round(a+(b-a)*p) for a,b in zip(start,end))


def frame_eat(f,n):
    t=f/n; c=Canvas()
    hx,hy=movement(t,(59,60),(50,45))
    profile(c,mouth_open=.32<=t<.50 or .62<=t<.80 and f%4<2)
    arm(c,(hx,hy))
    apple(c,hx-5,hy-18,bitten=t>=.48)
    c.outline(); return c


def frame_drink(f,n):
    t=f/n; c=Canvas()
    hx,hy=movement(t,(60,66),(54,52))
    profile(c,skin='E',shadow='e',hair='h',shirt='B',shirt_shadow='b',mouth_open=.35<=t<.62)
    arm(c,(hx,hy),skin='E',shadow='e',shirt='B',shirt_shadow='b')
    # Tall drinking glass; tilt towards the mouth while water level decreases.
    glass=Canvas(24,30)
    poly(glass,[(2,2),(21,2),(18,28),(5,28)],'W')
    poly(glass,[(4,4),(19,4),(16,25),(7,25)],'N')
    water_y=12 if t<.50 else 19
    poly(glass,[(6,water_y),(18,water_y),(16,25),(7,25)],'B')
    glass.rect(6,5,2,10,'W')
    glass.rect(7,25,10,2,'c')
    glass.outline()
    tilt=round(45*max(0,min(1,(66-hy)/14)))
    sprite=glass.im.rotate(tilt,resample=0,expand=True)
    # At contact the glass rim is to the left of its base, at the lips.
    c.im.alpha_composite(sprite,(hx-sprite.width//2,hy-8-sprite.height//2))
    c.rect(hx-3,hy-5,7,7,'E')
    c.outline(); return c


def frame_see(f,n):
    t=f/n; c=Canvas()
    # Large eye plus a real visible target, not a generic thought bubble.
    poly(c,[(4,36),(10,26),(21,22),(33,25),(43,36),(33,47),(21,50),(10,46)],'W')
    line(c,[(4,36),(10,26),(21,22),(33,25),(43,36)],'K',2)
    line(c,[(4,36),(10,46),(21,50),(33,47),(43,36)],'K',2)
    poly(c,[(22,26),(30,26),(34,31),(34,41),(30,46),(22,46),(18,41),(18,31)],'B')
    c.rect(24,30,7,12,'K');c.rect(25,30,3,3,'W')
    # Gaze lines terminate at the object; the object is already visible.
    for i in range(3):
        x=45+i*5
        c.rect(x,31-i,3,1,'n'); c.rect(x,41+i,3,1,'n')
    apple(c,61,28)
    if .25<=t<.70:
        for x,y in [(57,22),(75,21),(76,49),(58,49)]:
            c.rect(x,y,3,1,'Y');c.rect(x+1,y-1,1,3,'Y')
    c.outline(); return c


def gift(c,x,y):
    c.rect(x,y,14,13,'R');c.rect(x,y+10,14,3,'r')
    c.rect(x+5,y,4,13,'Y');c.rect(x,y+4,14,3,'Y')
    c.rect(x+2,y-3,5,3,'y');c.rect(x+8,y-3,5,3,'Y')


def frame_give(f,n):
    t=f/n; c=Canvas()
    draw_person(c,17,14,shirt='G',shirt_sh='g',hair='H',skin='S',skin_sh='s',expr='happy')
    draw_person(c,63,14,shirt='B',shirt_sh='b',hair='h',skin='E',skin_sh='e',girl=True,expr='happy')
    # Both arms attach to the figures' shoulders and meet the moving gift.
    p=max(0,min(1,(t-.15)/.48)); gx=round(23+20*p)
    left_hand=(min(gx+1,36),39)
    right_hand=(max(gx+13,45),39)
    line(c,[(23,33),(27,41),left_hand],'s',6)
    line(c,[(23,33),(27,40),left_hand],'S',4)
    line(c,[(57,33),(53,41),right_hand],'e',6)
    line(c,[(57,33),(53,40),right_hand],'E',4)
    gift(c,gx,31)
    if .12<=t<.80:
        draw_arrow_right(c,29,6,shaft=15,col='O')
    c.outline(); return c


CORE_ACTIONS = {
    'eat': (frame_eat, 'A connected hand lifts an apple to the mouth; a bite appears and the character chews.'),
    'drink': (frame_drink, 'A character raises and tilts a glass of water to the lips; the water level decreases.'),
    'see': (frame_see, 'An open eye looks toward an apple along a clear line of sight; the visible object is highlighted.'),
    'give': (frame_give, 'Two people transfer a wrapped gift from the giver on the left to the receiver on the right.'),
}
