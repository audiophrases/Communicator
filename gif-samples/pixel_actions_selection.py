"""Selection and collection actions with clear object relationships."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_commerce import apple


def frame_choose(f,n):
    t=f/n;c=Canvas()
    # Three visibly different options; a single option is selected.
    for x in (4,29,54):
        c.rect(x,15,22,32,'N');c.rect(x+2,17,18,28,'W')
    apple(c,15,31)
    poly(c,[(34,26),(44,26),(47,35),(39,40),(32,34)],'B')
    c.rect(37,20,5,8,'b')
    poly(c,[(58,37),(65,22),(73,37)],'Y')
    c.rect(63,32,5,5,'O')
    p=progress(t,.08,.56);x=round(13+27*p);y=round(62-16*p)
    line(c,[(x+5,73),(x,y+9),(x,y)],'S',7)
    if t>.56:
        c.rect(29,15,22,3,'G');c.rect(29,44,22,3,'G');c.rect(29,15,3,32,'G');c.rect(48,15,3,32,'G')
        line(c,[(34,7),(38,11),(47,3)],'G',3)
    c.outline();return c


def frame_collect(f,n):
    t=f/n;c=Canvas()
    # Scattered apples are gathered into a single open basket.
    starts=[(13,17),(39,14),(65,17)]
    for i,(sx,sy) in enumerate(starts):
        p=progress(t,.05+i*.25,.27+i*.25)
        x=round(sx+(28+i*11-sx)*p);y=round(sy+(50-sy)*p)
        apple(c,x,y)
    line(c,[(19,50),(19,40),(61,40),(61,50)],'K',2)
    poly(c,[(15,50),(65,50),(59,73),(21,73)],'T')
    c.rect(15,50,50,4,'t')
    for x in range(24,60,8):c.rect(x,56,3,13,'Y')
    c.rect(20,63,40,3,'t')
    c.outline();return c


def frame_add(f,n):
    t=f/n;c=Canvas()
    # An additional cube joins two existing cubes; the quantity increases.
    def cube(x,y,col,sh):
        c.rect(x,y,18,18,col);c.rect(x+2,y+2,14,3,'W');c.rect(x+13,y+5,3,11,sh);c.rect(x+2,y+14,11,2,sh)
    cube(9,53,'B','b');cube(30,53,'B','b')
    p=progress(t,.1,.76);x=round(57-6*p);y=round(12+41*p)
    cube(x,y,'O','r')
    c.rect(17,17,6,24,'G');c.rect(8,26,24,6,'G')
    if t<.76:poly(c,[(42,19),(47,19),(47,35),(51,35),(45,43),(39,35),(42,35)],'n')
    c.outline();return c


ACTION_SELECTION={
 'choose':(frame_choose,'A hand selects one of three different options, marking only the chosen option.'),
 'collect':(frame_collect,'Scattered apples are gathered together into one basket.'),
 'add':(frame_add,'A new cube joins two existing cubes, with a plus sign indicating the increase.'),
}
