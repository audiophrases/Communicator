"""Core feeling and apology scenes; connected gestures and visible context."""
from generate_pixel_direct import Canvas, draw_person, draw_portrait
from pixel_core_actions import poly, line
from pixel_core_mental import heart
from pixel_core_movement import progress
from pixel_core_questions import bubble
from pixel_core_pronouns import speech


def frame_feel(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,29,18,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='neutral')
    # Hand rests on the chest, indicating an internal feeling rather than a desired object.
    line(c,[(12,68),(19,60),(30,55)],'e',8)
    line(c,[(12,68),(19,60),(30,55)],'E',6)
    c.rect(27,51,10,7,'E')
    # A pulsing heart and sensation waves refer to the person's own internal experience.
    y=round(8-2*max(0,1-abs(t-.4)*5))
    heart(c,54,y)
    for dx in (0,5):
        line(c,[(49+dx,35),(54+dx,40),(49+dx,45)],'O',2)
    if .25<t<.75:
        line(c,[(39,46),(43,42),(47,46)],'Y',2)
    c.outline();return c


def cup(c,x,y,fallen=False):
    if fallen:
        poly(c,[(x,y+3),(x+18,y),(x+21,y+12),(x+3,y+15)],'B')
        c.rect(x+19,y+3,4,6,'C')
        poly(c,[(x+24,y+12),(x+31,y+10),(x+36,y+14),(x+29,y+17),(x+23,y+16)],'C')
    else:
        poly(c,[(x,y),(x+15,y),(x+12,y+20),(x+3,y+20)],'B')
        c.rect(x+2,y+2,11,3,'C')
        c.rect(x+13,y+4,6,9,'b')


def frame_sorry(f,n):
    t=f/n;c=Canvas()
    # A small cup is knocked over by visible hand contact, followed by regret.
    apologising=t>=.48
    draw_person(c,17,29 if apologising else 26,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='neutral')
    draw_person(c,64,26,shirt='G',shirt_sh='g',hair='A',girl=True,expr='neutral')
    c.rect(31,56,31,5,'T');c.rect(33,61,4,14,'t');c.rect(56,61,4,14,'t')
    if t<.34:
        x=round(26+14*progress(t,.05,.30))
        line(c,[(23,43),(29,44),(x,46)],'E',5)
        poly(c,[(40,43),(49,43),(47,55),(42,55)],'B')
        c.rect(42,44,5,2,'C');c.rect(48,46,3,5,'b')
    else:
        poly(c,[(43,48),(53,44),(57,51),(47,55)],'B')
        poly(c,[(43,53),(37,54),(35,52),(40,49),(44,50)],'C')
        if not apologising:
            line(c,[(23,43),(28,45),(34,46)],'E',5)
            c.rect(15,9,3,8,'R');c.rect(15,20,3,3,'R')
        else:
            # Hand to chest, bowed posture and regretful facial expression.
            line(c,[(23,46),(26,51),(17,45)],'E',5)
            c.rect(12,38,10,5,'E')
            line(c,[(14,41),(17,39),(20,41)],'K',1)
            bubble(c,2,1,39,23)
            # Broken heart represents remorse rather than liking or wanting.
            poly(c,[(10,9),(14,6),(18,9),(22,6),(26,9),(26,13),(18,20),(10,13)],'R')
            line(c,[(19,8),(16,12),(20,14),(17,19)],'W',2)
            if t>.78:
                line(c,[(58,44),(53,47),(49,44)],'S',5)
    c.outline();return c


CORE_FEELINGS={
 'feel':(frame_feel,'A character touches their own chest while a pulsing heart and sensation cues represent an internal feeling.'),
 'sorry':(frame_sorry,'A speaker accidentally knocks over another person’s cup, acknowledges the mistake and makes a conciliatory gesture.'),
}
