"""Individually drawn vegetables and pulses. Natural details and localized motion; visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_carrot(f,n):
    c=Canvas();t=f/n
    poly(c,[(18,23),(26,16),(40,21),(49,29),(47,40),(38,54),(13,74),(7,75),(9,64)],'O')
    poly(c,[(40,23),(49,29),(47,40),(38,54),(13,74),(7,75),(25,53),(37,37)],'o')
    line(c,[(20,27),(25,28),(29,32)],'T',3);line(c,[(13,44),(21,47)],'o',3);line(c,[(31,46),(36,48)],'T',2);line(c,[(12,60),(19,62)],'o',2)
    d=round(3*sin(t*2*pi));poly(c,[(36,22),(31,8+d),(38,5+d),(47,17),(48,4),(55,6),(55,20),(66,9-d),(73,13-d),(63,29),(47,30)],'G');line(c,[(42,23),(54,11)],'g',3);line(c,[(48,25),(66,16-d)],'g',2)
    c.outline();return c


def frame_onion(f,n):
    c=Canvas();t=f/n
    # A whole onion beside a cross-section with concentric layers.
    poly(c,[(24,8),(32,8),(35,18),(43,27),(48,39),(45,51),(36,59),(19,59),(8,52),(4,39),(10,27),(20,18)],'T')
    poly(c,[(32,19),(43,27),(48,39),(45,51),(36,59),(19,59),(12,53),(27,51),(36,40),(37,31)],'o');line(c,[(24,21),(17,34),(17,45),(23,52)],'L',3);line(c,[(29,21),(35,35),(33,46)],'H',2)
    for i in range(3):line(c,[(24+i*4,57),(21+i*6,63)],'H',1)
    x,y=54,54
    for r,col in ((21,'P'),(18,'W'),(14,'M'),(11,'W'),(7,'P'),(4,'L')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    d=round(2*sin(t*2*pi));line(c,[(27,8),(26+d,3)],'H',3);c.outline();return c


def frame_potato(f,n):
    c=Canvas();t=f/n
    poly(c,[(9,25),(18,15),(35,13),(47,18),(55,30),(67,38),(72,50),(66,62),(54,70),(37,72),(20,66),(8,54),(5,40)],'T')
    poly(c,[(10,46),(24,57),(42,59),(57,49),(67,38),(72,50),(66,62),(54,70),(37,72),(20,66),(8,54)],'o')
    for x,y in ((23,24),(42,29),(16,44),(38,49),(57,48),(50,61),(27,60)):
        c.rect(x,y,5,4,'H');c.rect(x+1,y+1,3,2,'T')
    c.rect(16,23,9,4,'L');c.rect(12,28,5,7,'L')
    d=round(2*sin(t*2*pi));line(c,[(42,29),(44,22+d),(49,20+d)],'g',2);c.rect(47,18+d,5,4,'G')
    c.outline();return c


def frame_pepper(f,n):
    c=Canvas();t=f/n
    # A bell pepper has broad lobes, glossy skin and a thick green stem.
    poly(c,[(16,19),(28,15),(39,20),(50,15),(63,20),(71,31),(70,49),(64,65),(55,73),(44,70),(36,74),(24,70),(15,59),(8,43),(9,30)],'R')
    poly(c,[(42,23),(48,30),(48,58),(43,69),(36,74),(31,67),(34,48),(34,30)],'r');poly(c,[(65,26),(71,31),(70,49),(64,65),(55,73),(52,65),(61,48)],'r');line(c,[(19,28),(16,39),(20,49)],'M',5)
    d=round(2*sin(t*2*pi));poly(c,[(29,20),(37,14),(37,6),(45,4+d),(51,9+d),(46,15),(51,20),(41,25)],'G');line(c,[(40,19),(44,8+d)],'g',3)
    c.outline();return c


def frame_beans(f,n):
    c=Canvas();t=f/n
    # An opening bean pod reveals a row of beans.
    poly(c,[(7,34),(16,22),(32,16),(50,14),(68,20),(75,30),(68,41),(53,45),(34,44),(17,40)],'g')
    poly(c,[(12,32),(23,24),(39,20),(55,20),(69,27),(65,33),(49,38),(32,37),(18,35)],'G')
    for i,x in enumerate((20,32,44,56,66)):
        y=31-(i%2)*2;poly(c,[(x-5,y-3),(x-2,y-6),(x+3,y-5),(x+5,y),(x+2,y+5),(x-4,y+4)],'L')
    for i,(x,y) in enumerate(((20,60),(38,62),(57,58))):
        d=round(2*sin(t*2*pi+i));poly(c,[(x-9,y-5+d),(x-3,y-10+d),(x+6,y-8+d),(x+10,y-2+d),(x+6,y+7+d),(x-1,y+9+d),(x-9,y+3+d)],'R');line(c,[(x-3,y-3+d),(x+2,y+d),(x-2,y+4+d)],'L',2)
    c.outline();return c


def frame_lentils(f,n):
    c=Canvas();t=f/n
    # Small flattened lentils are piled on a spoon and scattered below it.
    poly(c,[(9,12),(30,12),(42,23),(42,36),(30,47),(12,44),(5,33),(5,22)],'N');line(c,[(36,40),(71,72)],'D',9);line(c,[(39,40),(70,68)],'N',4)
    for i in range(17):
        x=13+(i%4)*7;y=19+(i//4)*5
        if y<41:poly(c,[(x-3,y),(x-1,y-2),(x+3,y-2),(x+4,y),(x+2,y+3),(x-2,y+3)],('G','T','g','O')[i%4])
    for i,(x,y) in enumerate(((11,59),(25,63),(39,57),(18,72),(33,73),(54,72))):
        d=round(2*sin(t*2*pi+i)) if i==2 else 0;poly(c,[(x-4,y+d),(x-2,y-2+d),(x+3,y-2+d),(x+4,y+d),(x+2,y+3+d),(x-2,y+3+d)],('T','g','O')[i%3])
    c.outline();return c


def frame_vegetables(f,n):
    c=Canvas();t=f/n
    # A varied harvest contains a carrot, leafy greens and a bell pepper.
    poly(c,[(13,23),(25,29),(29,40),(17,59),(5,67),(9,45)],'O');line(c,[(12,40),(20,43)],'o',3);poly(c,[(17,25),(10,10),(16,5),(25,19),(31,7),(37,11),(28,30)],'G')
    c.rect(34,24,7,31,'g');poly(c,[(25,27),(19,17),(23,9),(33,12),(39,4),(49,7),(53,16),(49,25),(42,29)],'G');c.rect(26,12,8,7,'g');c.rect(40,11,7,9,'g')
    poly(c,[(46,33),(55,27),(62,31),(69,27),(75,36),(73,54),(65,65),(55,63),(47,55),(43,43)],'R');line(c,[(60,33),(62,23)],'g',4);line(c,[(53,37),(51,46)],'M',3)
    poly(c,[(5,55),(75,55),(65,73),(15,73)],'T');c.rect(5,55,70,6,'H')
    for x in range(15,66,8):c.rect(x,62,3,9,'H')
    d=round(2*sin(t*2*pi));line(c,[(34,7),(34,12+d)],'Y',2);c.outline();return c


def frame_grain(f,n):
    c=Canvas();t=f/n
    # Wheat ears and individual cereal kernels represent grain.
    for x,y in ((19,13),(38,6),(56,16)):
        d=round(3*sin(t*2*pi+x));line(c,[(40,72),(x,43),(x+d,y+8)],'H',2)
        for i in range(5):
            yy=y+5+i*7;xx=x+d*(4-i)//4
            poly(c,[(xx,yy+7),(xx-9,yy+3),(xx-10,yy-3),(xx-3,yy),(xx,yy+4)],'Y');poly(c,[(xx,yy+7),(xx+9,yy+3),(xx+10,yy-3),(xx+3,yy),(xx,yy+4)],'y')
    for x,y in ((12,60),(23,69),(56,63),(67,70)):
        poly(c,[(x-5,y),(x-2,y-5),(x+4,y-4),(x+5,y),(x+1,y+5),(x-4,y+4)],'T');line(c,[(x,y-3),(x-1,y+3)],'H',1)
    c.outline();return c

FOOD_VEGETABLES={
 'carrot':(frame_carrot,'A tapered orange carrot has distinctive ridges and leafy green tops.'),
 'onion':(frame_onion,'A whole onion beside its layered purple-and-white cross-section.'),
 'potato':(frame_potato,'An irregular brown potato with visible eyes and a tiny sprout.'),
 'pepper':(frame_pepper,'A lobed red bell pepper with a thick green stem; vegetable sense.'),
 'beans':(frame_beans,'A green bean pod reveals beans, with individual kidney beans below.'),
 'lentils':(frame_lentils,'Small flattened lentils are displayed on a spoon and scattered below.'),
 'vegetables':(frame_vegetables,'A harvest basket contains a carrot, leafy greens and a bell pepper.'),
 'grain':(frame_grain,'Wheat ears and individual cereal kernels represent grain.'),
}
