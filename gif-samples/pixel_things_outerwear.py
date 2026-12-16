"""Individually drawn outerwear and footwear. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_coat(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*2*pi))
    poly(c,[(28,6),(52,6),(63,15),(74,49),(62,55),(55,32),(61+d,75),(19+d,75),(25,32),(18,55),(6,49),(17,15)],'T');poly(c,[(28,6),(40,16),(31,31),(23,19)],'H');poly(c,[(52,6),(40,16),(49,31),(57,19)],'H');line(c,[(40,17),(40+d,74)],'H',2)
    for y in (35,46,57,68):c.rect(36,y,4,4,'H');c.rect(44,y,4,4,'H')
    c.rect(23,44,12,5,'L');c.rect(45,44,12,5,'L');c.rect(20+d,70,40,5,'H');c.outline();return c


def frame_raincoat(f,n):
    c=Canvas();t=f/n
    poly(c,[(24,20),(25,11),(33,5),(47,5),(55,11),(56,20),(50,27),(30,27)],'Y');poly(c,[(31,13),(36,9),(44,9),(49,13),(49,20),(31,20)],'D');poly(c,[(25,21),(55,21),(64,28),(72,57),(60,61),(54,42),(57,74),(23,74),(26,42),(20,61),(8,57),(16,28)],'Y');line(c,[(40,22),(40,73)],'y',3);c.rect(38,28,5,7,'N');c.rect(27,51,10,9,'O');c.rect(44,51,10,9,'O');line(c,[(26,29),(26,43)],'L',3)
    for i,x in enumerate((7,16,65,73)):
        y=5+int((t*20+i*7)%27);line(c,[(x,y),(x-2,y+5)],'B',2)
    c.outline();return c


def frame_pyjamas(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*2*pi))
    poly(c,[(16,9),(33,9),(41,17),(48,34),(39,38),(33,27),(35,46),(13,46),(15,27),(8,38),(3,34),(9,17)],'C');poly(c,[(17,9),(24,17),(31,9),(34,15),(24,23),(14,15)],'B');line(c,[(24,23),(24,46)],'B',1)
    for y in (25,33,41):c.rect(23,y,3,3,'W')
    poly(c,[(43,28),(69,28),(72,40),(70+d,74),(59+d,74),(56,49),(53-d,74),(42-d,74),(40,40)],'C');c.rect(43,28,26,6,'B')
    for x,y in ((17,29),(29,36),(47,40),(62,39),(48,59),(64,63)):
        c.rect(x,y,5,2,'W');c.rect(x+1,y-2,2,6,'W')
    c.outline();return c


def frame_shoes(f,n):
    c=Canvas();t=f/n
    # A pair of low everyday lace-up shoes, each with a distinct toe and sole.
    for i,(x,y) in enumerate(((5,17),(25,43))):
        d=round(2*sin(t*2*pi+i));poly(c,[(x,y+18),(x+8,y+5),(x+18,y+3),(x+25,y+15),(x+39,y+19),(x+48,y+26),(x+48,y+33),(x,y+33)],'R');poly(c,[(x+8,y+6),(x+18,y+3),(x+23,y+11),(x+13,y+15)],'D');c.rect(x,y+30,48,5,'W');c.rect(x+2,y+35,44,3,'D');poly(c,[(x+29,y+19),(x+39,y+21),(x+46,y+26),(x+46,y+30),(x+29,y+30)],'M')
        for k in range(3):line(c,[(x+13+k*4,y+17+k*2),(x+20+k*4,y+13+k*2+d)],'W',2)
    c.outline();return c


def frame_boots(f,n):
    c=Canvas();t=f/n
    for i,(x,y) in enumerate(((8,6),(35,16))):
        poly(c,[(x,y),(x+23,y),(x+21,y+35),(x+30,y+39),(x+38,y+46),(x+38,y+55),(x,y+55)],'H');c.rect(x+2,y+3,19,7,'T');poly(c,[(x+3,y+11),(x+9,y+11),(x+8,y+38),(x+3,y+42)],'T');c.rect(x,y+52,38,5,'D');c.rect(x,y+57,10,4,'D');c.rect(x+28,y+57,10,4,'D');c.rect(x+14,y+16,7,5,'Y');c.rect(x+16,y+17,3,3,'H')
        d=round(2*sin(t*2*pi+i));line(c,[(x+24+d,y+43),(x+33+d,y+47)],'L',2)
    c.outline();return c


def frame_socks(f,n):
    c=Canvas();t=f/n
    for i,(x,y,col,sh) in enumerate(((9,8,'G','g'),(43,15,'P','p'))):
        d=round(2*sin(t*2*pi+i));poly(c,[(x,y),(x+20,y),(x+20,y+33),(x+27,y+39+d),(x+29,y+48+d),(x+22,y+56+d),(x+4,y+56+d),(x,y+48+d)],col);c.rect(x,y,20,7,'W');c.rect(x,y+12,20,4,'W');c.rect(x,y+20,20,4,'W');poly(c,[(x+20,y+33),(x+27,y+39+d),(x+29,y+48+d),(x+22,y+56+d),(x+16,y+56+d),(x+20,y+47)],sh)
    c.outline();return c


def frame_hat(f,n):
    c=Canvas();t=f/n
    # A brimmed hat with a rounded crown and ribbon.
    poly(c,[(22,45),(23,24),(30,12),(50,12),(57,24),(58,45)],'T');poly(c,[(30,14),(47,14),(52,24),(28,24)],'L');c.rect(23,35,34,10,'P');c.rect(40,37,8,6,'Y')
    d=round(2*sin(t*2*pi));poly(c,[(5,47),(16,42),(64,42),(75,47),(73,54+d),(62,60+d),(18,60+d),(7,54+d)],'H');poly(c,[(9,47),(20,43),(60,43),(71,47),(62,53+d),(18,53+d)],'T');line(c,[(13,48),(28,49),(53,49),(67,48)],'L',2);c.outline();return c


def frame_gloves(f,n):
    c=Canvas();t=f/n
    # A pair of warm five-finger gloves, mirrored and displayed side by side.
    for side in (-1,1):
        cx=40+side*19;d=round(2*sin(t*2*pi+side));pts=[(-12,63),(-12,41),(-18,32),(-17,25),(-12,23),(-7,32),(-7,13),(-3,9),(1,13),(1,29),(2,8),(6,6),(9,10),(9,30),(10,15),(14,12),(17,16),(17,33),(19,25),(23,24),(26,29),(24,43),(17,55),(16,63)]
        # Compress the horizontal extent to keep both gloves distinct inside the canvas.
        poly(c,[(cx+side*round(x*.65),y+d) for x,y in pts],'R');c.rect(cx-9,59+d,19,11,'r');c.rect(cx-7,62+d,15,3,'M')
    c.outline();return c

THINGS_OUTERWEAR={
 'coat':(frame_coat,'A long double-breasted coat has lapels, buttons and deep pockets.'),
 'raincoat':(frame_raincoat,'A hooded waterproof yellow coat protects against falling raindrops.'),
 'pyjamas':(frame_pyjamas,'A matching patterned nightwear top and loose trousers form a pair of pyjamas.'),
 'shoes':(frame_shoes,'Two low lace-up everyday shoes have distinct uppers, toes and soles.'),
 'boots':(frame_boots,'Two high leather boots have tall shafts, buckles and thick heels.'),
 'socks':(frame_socks,'Two soft knitted socks have ankle cuffs, contrasting stripes and shaped toes.'),
 'hat':(frame_hat,'A rounded hat has a broad brim and a decorative ribbon.'),
 'gloves':(frame_gloves,'Two mirrored five-finger winter gloves have knitted cuffs.'),
}
