"""Second-pass core designs: improve specific ambiguities identified in review."""
from generate_pixel_direct import Canvas, draw_person, draw_portrait, draw_arrow_right
from pixel_core_actions import poly, line
from pixel_core_pronouns import speech, marker
from pixel_core_needs import thought, ball
from pixel_core_movement import progress
from pixel_core_questions import question, bubble
from pixel_core_mental import tick


def frame_you(f,n):
    t=f/n;c=Canvas()
    draw_person(c,22,29,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    draw_person(c,56,29,shirt='G',shirt_sh='g',hair='h',expr='happy')
    # Balloon has a tail pointing to the speaker and content identifying the addressee.
    poly(c,[(9,3),(66,3),(71,8),(71,18),(66,23),(24,23),(18,28),(18,23),(9,23),(4,18),(4,8)],'W')
    for x in (20,27,34):c.rect(x,10,4,4,'p')
    poly(c,[(44,9),(57,9),(57,6),(64,13),(57,20),(57,17),(44,17)],'G')
    line(c,[(28,48),(33,44),(40,43)],'e',6);line(c,[(28,48),(33,44),(40,43)],'E',4)
    if .25<t<.75:c.rect(46,73,20,3,'G')
    c.outline();return c


def third_person(f,n,female):
    t=f/n;c=Canvas()
    # Speaker and listener converse on the left. The separate third person is on the right.
    draw_person(c,12,31,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    draw_person(c,34,31,shirt='G',shirt_sh='g',hair='h',expr='happy')
    speech(c,3,7)
    c.rect(2,75,43,3,'P')
    c.rect(49,31,2,43,'N')
    draw_person(c,65,23,shirt='B',shirt_sh='b',hair='A' if female else 'h',girl=female,expr='neutral')
    marker(c,65,2,t)
    c.rect(55,72,21,3,'O')
    c.outline();return c


def frame_he(f,n):return third_person(f,n,False)
def frame_she(f,n):return third_person(f,n,True)


def backpack(c,x,y,colour,shadow):
    c.rect(x+5,y,12,6,shadow);c.rect(x+8,y+2,6,4,'W')
    poly(c,[(x+4,y+5),(x+18,y+5),(x+22,y+10),(x+22,y+27),(x,y+27),(x,y+10)],colour)
    c.rect(x+3,y+17,16,8,shadow);c.rect(x+5,y+18,12,2,'W')


def frame_my(f,n):
    t=f/n;c=Canvas()
    draw_person(c,19,23,shirt='P',shirt_sh='p',hair='H',skin='E',skin_sh='e',expr='happy')
    draw_person(c,61,23,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    speech(c,3,1)
    backpack(c,8,49,'P','p');backpack(c,50,49,'G','g')
    # Separate ownership zones and a marker selecting the speaker's matching bag.
    c.rect(39,30,2,47,'n')
    poly(c,[(33,31),(37,31),(37,43),(40,43),(35,50),(30,43),(33,43)],'O')
    if .25<t<.75:c.rect(5,77,29,2,'P')
    c.outline();return c


def frame_how(f,n):
    t=f/n;c=Canvas()
    # An unassembled object on the left, its completed form on the right.
    c.rect(4,51,19,8,'T');c.rect(7,40,5,9,'t');c.rect(17,35,5,12,'t')
    c.rect(58,41,20,8,'T');c.rect(60,49,5,24,'t');c.rect(71,49,5,24,'t')
    # Unknown tool/procedure between the parts and the finished table.
    draw_arrow_right(c,22,48,shaft=18,col='O')
    bubble(c,28,2,28,34)
    question(c,37,8,2,'P' if .25<t<.75 else 'p')
    line(c,[(31,73),(45,60)],'n',5)
    c.rect(40,56,12,6,'n');c.rect(41,57,9,3,'W')
    c.outline();return c


def frame_not(f,n):
    t=f/n;c=Canvas()
    # A specific, recognisable example is crossed out, without a traffic prohibition ring.
    ball(c,25,25)
    c.rect(12,13,56,3,'N');c.rect(12,64,56,3,'N');c.rect(12,13,3,54,'N');c.rect(65,13,3,54,'N')
    # The cross appears over the example as a grammatical negation marker.
    if t>=.16:
        line(c,[(17,17),(62,62)],'W',8);line(c,[(62,17),(17,62)],'W',8)
        line(c,[(17,17),(62,62)],'R',5);line(c,[(62,17),(17,62)],'R',5)
    c.outline();return c


CORE_REVISIONS={
 'you':(frame_you,'A speaker directly addresses a nearby listener through a directed speech balloon and short pointing gesture.'),
 'he':(frame_he,'A speaker-listener pair refers to a separate highlighted male third-person character.'),
 'she':(frame_she,'A speaker-listener pair refers to a separate highlighted female third-person character.'),
 'my':(frame_my,'Two people have matching personal bags; the speaker identifies their own bag.'),
 'how':(frame_how,'Separate table parts and a finished table surround an unknown method and tool cue.'),
 'not':(frame_not,'A visible example is negated by an appearing cross, rather than a traffic prohibition sign.'),
}
