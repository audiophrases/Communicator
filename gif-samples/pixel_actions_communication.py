"""Communication actions: distinguish receiving sound, producing speech and looking."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_core_questions import bubble


def sound_waves(c,x,y,phase):
    for i in range(3):
        if phase>=i:
            r=5+4*i
            line(c,[(x+i*5,y-r),(x+i*5+3,y-r//2),(x+i*5+3,y+r//2),(x+i*5,y+r)],'O',2)


def frame_listen(f,n):
    t=f/n;c=Canvas()
    # Ear close-up, plus a small sound source. Waves progress toward the ear.
    poly(c,[(43,9),(59,9),(70,17),(72,32),(67,45),(59,53),(56,66),(45,70),(37,64),(37,52),(43,42),(38,30),(38,19)],'S')
    poly(c,[(45,18),(57,15),(64,22),(64,33),(55,44),(51,53),(49,60),(44,61),(44,53),(50,41),(46,33),(43,27)],'s')
    line(c,[(48,28),(55,23),(59,27),(57,35),(50,39)],'E',4)
    c.rect(6,30,7,17,'B');poly(c,[(13,30),(23,22),(23,55),(13,47)],'b')
    sound_waves(c,27,39,min(2,int(t*4)))
    c.outline();return c


def frame_speak(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,29,25,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    # Speaker's visible mouth changes while speech accumulates in the bubble.
    c.rect(22,47,14,9,'S')
    if int(t*8)%2==0:
        c.rect(25,49,9,5,'K');c.rect(26,49,7,1,'W');c.rect(27,52,5,1,'R')
    else:
        line(c,[(24,50),(28,52),(34,50)],'K',2)
    bubble(c,39,2,38,28)
    for i in range(3):
        if t>=i*.19:
            c.rect(45,8+i*5,25-i*4,2,'b')
    c.outline();return c


def eye(c,cx,cy,dx=0):
    poly(c,[(cx-15,cy),(cx-9,cy-7),(cx+5,cy-9),(cx+15,cy),(cx+6,cy+8),(cx-8,cy+7)],'W')
    c.rect(cx-4+dx,cy-6,9,12,'B');c.rect(cx-1+dx,cy-3,4,7,'K');c.rect(cx-2+dx,cy-4,2,2,'W')


def frame_look(f,n):
    t=f/n;c=Canvas()
    p=progress(t,.12,.55)
    eye(c,22,39,round(5*p))
    # A familiar striped ball gives the gaze a concrete target.
    poly(c,[(60,27),(68,27),(75,34),(75,44),(68,51),(60,51),(53,44),(53,34)],'R')
    poly(c,[(57,30),(62,27),(72,47),(67,51)],'Y')
    c.rect(57,32,3,3,'W')
    if t>.35:
        for x in (41,46,51):c.rect(x,39,2,2,'O')
    c.outline();return c


def frame_watch(f,n):
    t=f/n;c=Canvas()
    from pixel_actions_locomotion import actor
    # The profile viewer faces the screen instead of the audience.
    actor(c,19,53,((4,10),(6,20),(-3,10),(-5,20)),((-5,-3),(-7,4),(7,-4),(9,4)),shirt='P',shadow='p')
    c.rect(42,8,35,42,'K');c.rect(45,12,28,28,'C');c.rect(46,45,24,3,'N');c.rect(55,50,5,8,'n');c.rect(49,58,17,3,'n')
    for x in (33,36,39):c.rect(x,28,2,1,'O')
    c.rect(45,33,28,7,'G');x=round(47+18*progress(t,.08,.8))
    c.rect(x,21,6,6,'R');c.rect(x+1,19,4,2,'R')
    c.rect(x+1,27,4,6,'B')
    c.outline();return c


ACTION_COMMUNICATION={
 'listen':(frame_listen,'Sound waves from a speaker travel toward a clearly visible ear.'),
 'speak':(frame_speak,'A speaker opens and closes their mouth as a speech bubble fills with lines.'),
 'look':(frame_look,'Eyes turn toward a visible target with a gaze-direction cue.'),
 'watch':(frame_watch,'A person keeps their attention on a moving scene displayed on a screen.'),
}
