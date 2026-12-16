"""Evaluation, location, time, quantity and intensity core vocabulary."""
from generate_pixel_direct import Canvas, draw_person, draw_portrait
from pixel_core_actions import poly, line, apple
from pixel_core_mental import tick
from pixel_core_movement import progress
from pixel_core_descriptions import sparkle


def thumb(c,x,y,up):
    p=[(0,20),(11,20),(11,14),(18,3),(20,0),(26,1),(29,7),(27,17),(39,17),(44,21),(43,27),(40,30),(40,38),(35,43),(11,43),(11,37),(0,37)]
    if not up:p=[(a,43-b) for a,b in p]
    poly(c,[(x+a,y+b) for a,b in p],'S')
    c.rect(x,y+(20 if up else 6),11,18,'B')
    line(c,[(x+12,y+23),(x+34,y+23)],'s',2)


def evaluation(f,n,good):
    t=f/n;c=Canvas()
    thumb(c,17,18,good)
    if good:
        tick(c,51,4)
        if .25<t<.75:sparkle(c,13,9)
    else:
        line(c,[(53,5),(70,22)],'R',5);line(c,[(70,5),(53,22)],'R',5)
        if .25<t<.75:
            line(c,[(8,7),(13,14)],'R',2);line(c,[(6,20),(13,21)],'R',2)
    c.outline();return c


def frame_good(f,n):return evaluation(f,n,True)
def frame_bad(f,n):return evaluation(f,n,False)


def frame_here(f,n):
    t=f/n;c=Canvas()
    # The speaker and highlighted location coincide, rather than a remote destination.
    draw_person(c,40,18,shirt='P',shirt_sh='p',hair='H',expr='happy')
    poly(c,[(8,66),(18,61),(61,61),(72,66),(62,73),(18,73)],'G')
    line(c,[(25,66),(55,66)],'g',2)
    # Downward arrows converge on the ground immediately beneath the speaker.
    offset=round(2*max(0,1-abs(t-.5)*4))
    for x in (11,69):
        poly(c,[(x-3,36+offset),(x+3,36+offset),(x+3,49+offset),(x+7,49+offset),(x,58+offset),(x-7,49+offset),(x-3,49+offset)],'O')
    c.outline();return c


def frame_now(f,n):
    t=f/n;c=Canvas()
    # Timeline: current instant at centre, surrounded by muted past/future positions.
    c.rect(6,61,68,4,'n')
    for x in (12,26,54,68):c.rect(x-1,57,3,12,'n')
    c.rect(37,54,7,18,'R')
    poly(c,[(26,10),(53,10),(64,21),(64,39),(53,50),(26,50),(15,39),(15,21)],'W')
    for x,y in [(39,14),(57,29),(39,44),(21,29)]:c.rect(x,y,3,3,'K')
    line(c,[(40,30),(40,18)],'K',3)
    line(c,[(40,30),(51,33)],'K',3)
    if .2<t<.8:
        c.rect(38,51,5,8,'R');sparkle(c,70,12,'Y')
    c.outline();return c


def frame_more(f,n):
    t=f/n;c=Canvas()
    # Two original objects plus two more; the count increases visibly.
    apple(c,12,43);apple(c,40,43)
    if t>=.22:
        y=round(5+22*progress(t,.22,.46))
        apple(c,12,y)
    if t>=.50:
        y=round(5+22*progress(t,.50,.74))
        apple(c,40,y)
    c.rect(62,23,5,20,'g');c.rect(54,31,21,5,'g')
    c.outline();return c


def frame_very(f,n):
    t=f/n;c=Canvas()
    # An intensity scale progresses to its emphatic upper end, not a count of objects.
    for i in range(5):
        h=10+i*9;x=7+i*13
        col=('G','G','Y','O','R')[i] if t>=i*.13 else 'N'
        c.rect(x,72-h,10,h,col)
    c.rect(5,73,67,3,'n')
    if t>=.52:
        c.rect(62,4,7,12,'R');c.rect(62,19,7,5,'R')
        sparkle(c,51,11,'Y')
    c.outline();return c


CORE_EVALUATION={
 'good':(frame_good,'A clear thumbs-up gesture paired with a positive check mark.'),
 'bad':(frame_bad,'A clear thumbs-down gesture paired with a negative cross, contrasting with good.'),
 'here':(frame_here,'Arrows identify the highlighted ground immediately underneath the stationary speaker.'),
 'now':(frame_now,'A clock points to the current instant marked in red at the centre of a timeline.'),
 'more':(frame_more,'Two apples are joined by two additional apples, with a plus sign reinforcing increasing quantity.'),
 'very':(frame_very,'An intensity meter rises to its strongest level, emphasised by an exclamation mark.'),
}
