"""Question words distinguished by the type of information being requested."""
from generate_pixel_direct import Canvas, draw_person
from pixel_core_actions import poly, line
from pixel_core_needs import ball
from pixel_core_pronouns import marker


def question(c,x,y,scale=1,col='P'):
    # Compact pixel glyph, independent from installed fonts.
    rows=['01110','11011','00011','00110','01100','01100','00000','01100','01100']
    for yy,row in enumerate(rows):
        for xx,v in enumerate(row):
            if v=='1':c.rect(x+xx*scale,y+yy*scale,scale,scale,col)


def bubble(c,x,y,w,h):
    poly(c,[(x+5,y),(x+w-6,y),(x+w-1,y+5),(x+w-1,y+h-6),(x+w-6,y+h-1),(x+5,y+h-1),(x,y+h-6),(x,y+5)],'W')
    poly(c,[(x+8,y+h-2),(x+17,y+h-2),(x+8,y+h+7)],'W')


def frame_question(f,n):
    t=f/n;c=Canvas()
    bubble(c,10,5,60,62)
    question(c,25,9,6,'P' if .25<t<.75 else 'p')
    c.outline();return c


def frame_what(f,n):
    t=f/n;c=Canvas()
    # An unidentified object is concealed under a cloth on a table.
    c.rect(8,63,64,5,'T');c.rect(12,68,5,9,'t');c.rect(63,68,5,9,'t')
    poly(c,[(18,59),(18,44),(23,33),(28,31),(28,24),(49,24),(49,31),(56,36),(62,59)],'B')
    line(c,[(22,58),(29,37),(31,26)],'b',2)
    line(c,[(57,58),(50,37),(47,26)],'b',2)
    question(c,33,1,2,'P')
    if .25<t<.75:question(c,32,36,3,'W')
    else:question(c,34,38,2,'W')
    c.outline();return c


def frame_who(f,n):
    t=f/n;c=Canvas()
    draw_person(c,15,28,shirt='G',shirt_sh='g',hair='h',expr='happy')
    draw_person(c,65,28,shirt='R',shirt_sh='r',hair='A',girl=True,expr='happy')
    # Unknown identity is represented as a person-shaped silhouette.
    poly(c,[(33,15),(47,15),(52,21),(52,32),(46,38),(53,44),(55,56),(48,57),(48,73),(41,73),(40,59),(39,73),(32,73),(32,57),(25,56),(27,44),(34,38),(28,32),(28,21)],'n')
    question(c,35,19,2,'W')
    if .25<t<.75:marker(c,40,0,t)
    c.outline();return c


def frame_when(f,n):
    t=f/n;c=Canvas()
    # Clock and calendar specify an unknown time/date.
    poly(c,[(12,5),(39,5),(49,15),(49,37),(39,47),(12,47),(2,37),(2,15)],'W')
    line(c,[(25,26),(25,12)],'K',3);line(c,[(25,26),(36,30)],'K',3)
    for x,y in [(25,9),(43,25),(25,41),(7,25)]:c.rect(x,y,2,2,'n')
    c.rect(34,36,42,38,'W');c.rect(34,36,42,10,'R')
    c.rect(43,32,4,9,'n');c.rect(63,32,4,9,'n')
    for y in (50,58,66):
        for x in (39,47,55,63):c.rect(x,y,5,5,'N')
    question(c,57,3,3,'P' if .25<t<.75 else 'p')
    c.outline();return c


def frame_where(f,n):
    t=f/n;c=Canvas()
    # Folded map and an unknown location marker.
    poly(c,[(5,19),(26,12),(49,20),(75,12),(75,66),(49,74),(26,65),(5,72)],'W')
    poly(c,[(7,21),(25,15),(25,63),(7,68)],'G')
    poly(c,[(50,22),(73,15),(73,63),(50,71)],'G')
    line(c,[(10,49),(26,40),(49,47),(70,31)],'B',5)
    line(c,[(12,27),(35,31),(43,57),(69,57)],'T',3)
    y=4+(2 if .25<t<.75 else 0)
    poly(c,[(32,y),(48,y),(55,y+7),(55,y+21),(40,y+39),(25,y+21),(25,y+7)],'R')
    question(c,35,y+5,2,'W')
    c.outline();return c


def frame_how(f,n):
    t=f/n;c=Canvas()
    # A process with a missing intermediate step: ask how to get from start to result.
    c.rect(5,45,19,19,'B');c.rect(57,45,19,19,'G')
    c.rect(29,43,22,23,'W')
    question(c,35,45,2,'P')
    for x in (24,51):poly(c,[(x,51),(x+4,51),(x+4,48),(x+8,55),(x+4,62),(x+4,59),(x,59)],'O')
    question(c,32,3,3,'P' if .25<t<.75 else 'p')
    c.outline();return c


CORE_QUESTIONS={
 '?':(frame_question,'A large question mark inside a speech bubble identifies a question without specifying its type.'),
 'what':(frame_what,'An unknown object is concealed on a table and marked with a question mark.'),
 'who':(frame_who,'An unidentified person-shaped silhouette appears between two known people.'),
 'when':(frame_when,'A clock and calendar accompany a question mark, identifying an unknown time or date.'),
 'where':(frame_where,'A question-mark location pin sits on a folded map, asking for an unknown place.'),
 'how':(frame_how,'A start and result are linked by a missing intermediate step, asking about the method.'),
}
