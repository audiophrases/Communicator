"""Repair actions with observable broken-to-working transitions."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress


def wrench(c,x,y):
    line(c,[(x,y),(x+18,y-18)],'n',7)
    poly(c,[(x+12,y-20),(x+17,y-25),(x+24,y-25),(x+19,y-20),(x+24,y-15),(x+29,y-20),(x+29,y-13),(x+23,y-8),(x+16,y-10)],'N')
    c.rect(x-2,y-2,4,4,'W')


def frame_fix(f,n):
    t=f/n;c=Canvas()
    # Detached wheel is reattached to a toy car.
    poly(c,[(7,36),(17,32),(25,18),(43,18),(53,32),(65,36),(65,52),(7,52)],'B')
    poly(c,[(23,31),(28,22),(40,22),(48,31)],'C')
    c.rect(10,38,51,3,'C')
    c.rect(10,46,5,4,'R');c.rect(59,38,5,5,'Y')
    def wheel(x,y):
        poly(c,[(x-5,y-9),(x+5,y-9),(x+9,y-5),(x+9,y+5),(x+5,y+9),(x-5,y+9),(x-9,y+5),(x-9,y-5)],'K')
        c.rect(x-4,y-4,9,9,'N');c.rect(x-1,y-1,3,3,'W')
    wheel(19,53)
    p=progress(t,.1,.7);x=round(66-14*p);y=round(68-15*p)
    wheel(x,y)
    if t<.7:line(c,[(76,76),(x+7,y+6),(x+4,y+3)],'S',6)
    else:line(c,[(29,7),(34,12),(45,2)],'G',3)
    c.outline();return c


def frame_repair(f,n):
    t=f/n;c=Canvas()
    # A leaking pipe is tightened with a wrench until the leak stops.
    c.rect(5,25,70,17,'N');c.rect(5,28,70,4,'W');c.rect(5,38,70,4,'n')
    c.rect(31,21,18,25,'T');c.rect(34,23,12,21,'Y');c.rect(39,23,3,21,'O')
    if t<.65:
        for k in range(2):
            yy=round(47+((t*32+k*12)%23))
            poly(c,[(40,yy),(35,yy+7),(36,yy+11),(44,yy+11),(45,yy+7)],'C')
    p=progress(t,.1,.65)
    wrench(c,round(10+11*p),round(71-18*p))
    if t>.7:line(c,[(56,55),(61,60),(73,49)],'G',4)
    c.outline();return c


ACTION_REPAIRS={
 'fix':(frame_fix,'A detached toy-car wheel is put back into its correct position.'),
 'repair':(frame_repair,'A leaking pipe connection is tightened with a wrench, stopping the leak.'),
}
