"""Individual African and Asian wildlife illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_lion(f,n):
    c=Canvas();t=f/n
    d=round(4*sin(t*2*pi));line(c,[(15,40),(7,32),(8+d,20)],'T',4);c.rect(5+d,15,7,9,'H');poly(c,[(14,31),(40,30),(50,40),(46,56),(16,56),(10,45)],'Y');
    for x,col in ((16,'Y'),(25,'y'),(39,'Y'),(47,'y')):c.rect(x,51,7,20,col);c.rect(x-1,69,9,5,'T')
    poly(c,[(42,16),(50,9),(64,9),(75,21),(76,39),(69,52),(55,57),(43,49),(37,32)],'H');poly(c,[(46,23),(54,16),(66,17),(72,28),(69,43),(58,48),(47,40)],'Y');c.rect(50,27,5,4,'K');c.rect(64,27,5,4,'K');poly(c,[(51,35),(66,35),(70,41),(62,47),(53,44)],'L');c.rect(57,35,7,4,'K');line(c,[(60,39),(60,44),(55,43)],'H',1);line(c,[(60,44),(65,43)],'H',1);c.outline();return c


def frame_tiger(f,n):
    c=Canvas();t=f/n
    d=round(5*sin(t*2*pi));line(c,[(14,39),(6,31),(9+d//2,18)],'O',7);c.rect(6+d//2,16,6,6,'D');poly(c,[(14,27),(42,27),(53,37),(50,53),(17,56),(10,45)],'O');poly(c,[(17,45),(48,45),(47,54),(18,54)],'L');
    for x in (19,30,41):poly(c,[(x,28),(x+6,28),(x+3,42)],'D')
    for x,col in ((16,'O'),(26,'o'),(41,'O'),(48,'o')):c.rect(x,50,6,20,col);c.rect(x,59,6,3,'D');c.rect(x-1,69,8,5,'L')
    poly(c,[(46,20),(54,15),(68,17),(74,27),(72,43),(62,51),(49,45),(43,32)],'O');poly(c,[(46,21),(44,12),(50,9),(57,17)],'D');poly(c,[(65,18),(70,10),(76,14),(74,24)],'D');c.rect(50,15,4,4,'W');c.rect(70,15,3,4,'W');poly(c,[(55,18),(60,28),(64,18)],'D');line(c,[(46,30),(53,33)],'D',3);line(c,[(72,30),(66,33)],'D',3);c.rect(52,27,4,4,'K');c.rect(65,27,4,4,'K');poly(c,[(49,36),(60,33),(72,36),(67,45),(59,48),(50,44)],'W');c.rect(57,35,7,4,'H');line(c,[(60,39),(60,44)],'K',1);c.outline();return c


def frame_elephant(f,n):
    c=Canvas();t=f/n
    poly(c,[(8,27),(20,17),(43,18),(55,30),(54,53),(15,56),(7,44)],'N');line(c,[(10,34),(5,47),(7,56)],'D',3);
    for x,col in ((14,'N'),(24,'n'),(39,'N'),(48,'n')):c.rect(x,49,9,23,col);c.rect(x,69,9,4,'D')
    poly(c,[(44,17),(59,12),(70,21),(73,36),(66,47),(51,48),(43,34)],'N');poly(c,[(43,22),(32,15),(25,23),(28,43),(40,49),(51,38),(53,25)],'n');poly(c,[(43,26),(33,22),(31,28),(34,39),(42,41),(47,33)],'M');c.rect(60,25,5,4,'K');d=round(5*sin(t*2*pi));line(c,[(67,35),(69,48),(67,60),(59+d,65),(55+d,58)],'N',10);poly(c,[(64,38),(70,42),(72,54),(66,48)],'W');c.outline();return c


def frame_giraffe(f,n):
    c=Canvas();t=f/n
    d=round(3*sin(t*2*pi));line(c,[(12,36),(6,43),(8+d,55)],'H',3);c.rect(6+d,53,5,7,'H');poly(c,[(13,31),(35,30),(46,40),(43,49),(15,49),(9,40)],'Y');poly(c,[(36,36),(44,11),(54,11),(51,42),(44,49)],'Y');poly(c,[(44,10),(56,7),(68,12),(72,20),(66,27),(53,25),(45,19)],'Y');c.rect(48,4,4,9,'T');c.rect(58,3,4,9,'T');c.rect(47,3,6,4,'H');c.rect(57,3,6,4,'H');poly(c,[(47,13),(39,10),(39,16),(47,19)],'T');c.rect(61,14,4,4,'K');c.rect(66,21,5,3,'H');
    for x,y in ((16,33),(28,35),(20,43),(39,40),(45,29),(47,19),(53,13)):poly(c,[(x,y),(x+5,y-2),(x+8,y+3),(x+4,y+7),(x-2,y+5)],'H')
    for x,shift in ((16,d),(24,-d),(36,-d),(43,d)):line(c,[(x,47),(x+shift//2,60),(x+shift,72)],'Y',4);c.rect(x+shift-2,70,6,4,'H')
    c.outline();return c


def frame_zebra(f,n):
    c=Canvas();t=f/n
    d=round(4*sin(t*2*pi));line(c,[(14,32),(7,40),(8+d,56)],'D',3);c.rect(6+d,54,6,7,'D');poly(c,[(13,28),(43,27),(51,36),(48,51),(17,53),(10,42)],'W');poly(c,[(39,30),(45,17),(55,13),(63,21),(56,43),(47,48)],'W');poly(c,[(42,27),(45,14),(52,10),(57,13),(50,25)],'D');poly(c,[(55,15),(52,6),(57,6),(61,15),(65,6),(69,8),(67,19)],'W');poly(c,[(57,17),(68,20),(75,33),(71,42),(61,40),(54,30)],'W');poly(c,[(66,30),(75,32),(71,42),(64,40)],'D');c.rect(63,23,4,4,'K');
    for x in (17,27,37):line(c,[(x,28),(x+4,37),(x+1,51)],'D',4)
    line(c,[(46,22),(56,27)],'D',3);line(c,[(44,32),(53,36)],'D',3);line(c,[(57,19),(62,30)],'D',3)
    for x,shift in ((16,d),(25,-d),(40,-d),(48,d)):line(c,[(x,49),(x+shift//2,60),(x+shift,71)],'W',5);c.rect(x+shift//2-2,58,5,3,'D');c.rect(x+shift-3,69,7,5,'D')
    c.outline();return c


def frame_hippo(f,n):
    c=Canvas();t=f/n
    c.rect(5,49,70,25,'C');poly(c,[(8,31),(22,18),(44,17),(56,29),(58,51),(47,61),(19,61),(8,49)],'P');poly(c,[(14,35),(43,35),(48,52),(18,57)],'p');d=round(2*sin(t*2*pi));poly(c,[(44,18+d),(59,16+d),(71,24+d),(73,38+d),(68,50+d),(51,50+d),(43,38+d)],'P');poly(c,[(46,20+d),(43,10+d),(50,8+d),(55,18+d)],'P');poly(c,[(62,18+d),(67,9+d),(73,12+d),(72,23+d)],'P');c.rect(48,13+d,4,4,'M');c.rect(67,14+d,4,4,'M');c.rect(53,26+d,5,4,'K');c.rect(65,26+d,5,4,'K');poly(c,[(48,37+d),(56,32+d),(71,35+d),(76,43+d),(73,54+d),(53,55+d),(46,48+d)],'M');c.rect(55,39+d,5,4,'p');c.rect(68,39+d,5,4,'p');line(c,[(52,49+d),(70,49+d)],'D',2)
    for i in range(3):x=6+int((t*18+i*19)%54);c.rect(x,64+i%2*5,12,2,'W')
    c.outline();return c


def frame_camel(f,n):
    c=Canvas();t=f/n
    # Two humps, long curved neck and broad padded feet.
    d=round(3*sin(t*2*pi));line(c,[(13,36),(7,43),(8+d,54)],'H',3);poly(c,[(12,34),(19,20),(27,19),(34,33),(41,19),(49,20),(54,35),(50,49),(18,51),(10,44)],'T');poly(c,[(47,35),(53,23),(55,12),(63,12),(64,32),(54,48)],'T');poly(c,[(56,12),(64,8),(72,14),(76,22),(73,29),(62,27),(55,20)],'T');poly(c,[(56,13),(51,7),(56,5),(61,12)],'H');c.rect(65,15,4,4,'K');c.rect(72,23,4,3,'H');poly(c,[(20,38),(46,38),(46,48),(20,49)],'L');
    for x,shift in ((18,d),(26,-d),(43,-d),(50,d)):line(c,[(x,48),(x+shift//2,59),(x+shift,70)],'T',5);c.rect(x+shift-3,69,9,5,'H')
    c.outline();return c


def frame_kangaroo(f,n):
    c=Canvas();t=f/n
    d=round(4*abs(sin(t*4*pi)));poly(c,[(31,45-d),(21,54-d),(6,61-d),(5,67-d),(24,65-d),(43,54-d)],'H');poly(c,[(32,25-d),(44,23-d),(54,35-d),(54,53-d),(44,63-d),(29,56-d),(27,42-d)],'T');poly(c,[(39,29-d),(49,34-d),(50,49-d),(42,57-d),(34,49-d)],'L');poly(c,[(38,19-d),(36,7-d),(41,5-d),(46,18-d),(51,7-d),(56,8-d),(54,23-d)],'T');poly(c,[(41,19-d),(52,16-d),(62,23-d),(67,31-d),(61,36-d),(48,32-d),(40,27-d)],'T');c.rect(56,24-d,4,4,'K');c.rect(63,29-d,4,3,'H');line(c,[(48,36-d),(56,44-d),(62,42-d)],'T',5);poly(c,[(30,49-d),(41,48-d),(50,58-d),(44,67-d),(58,68-d),(61,73-d),(39,73-d),(33,64-d),(26,58-d)],'T');c.rect(39,44-d,10,7,'H');poly(c,[(40,43-d),(41,36-d),(45,33-d),(49,37-d),(48,45-d)],'Y');c.rect(46,39-d,2,2,'K');c.outline();return c

ANIMALS_SAVANNA={
 'lion':(frame_lion,'A male lion with a broad mane and a tufted, swishing tail.'),
 'tiger':(frame_tiger,'An orange tiger with distinctive black stripes and a moving tail.'),
 'elephant':(frame_elephant,'An elephant has large ears, tusks, thick legs and a curling trunk.'),
 'giraffe':(frame_giraffe,'A spotted giraffe with a very long neck and a gentle stepping movement.'),
 'zebra':(frame_zebra,'A black-and-white striped zebra with an upright mane and moving legs.'),
 'hippo':(frame_hippo,'A broad-muzzled hippopotamus moves gently in water.'),
 'camel':(frame_camel,'A two-humped Bactrian camel with a long neck and broad padded feet.'),
 'kangaroo':(frame_kangaroo,'A kangaroo with a powerful tail and hind legs hops with a joey in its pouch.'),
}
