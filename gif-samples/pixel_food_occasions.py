"""Individually drawn meals and eating occasions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_breakfast(f,n):
    c=Canvas();t=f/n
    # Sunrise, toast, egg and a hot drink establish the morning meal.
    c.rect(23,5,34,25,'B');c.rect(26,8,28,19,'C');c.rect(26,22,28,5,'G');y=22-round(9*min(1,t*1.7));c.rect(35,y,10,9,'Y');c.rect(39,8,3,19,'W')
    c.rect(5,57,70,17,'T');poly(c,[(6,54),(13,42),(35,42),(43,54),(35,65),(13,65)],'W');poly(c,[(12,45),(14,37),(31,37),(35,44),(33,58),(14,58)],'H');c.rect(16,44,15,10,'L')
    poly(c,[(34,53),(41,46),(50,48),(54,55),(49,63),(38,62)],'W');c.rect(42,52,7,7,'Y')
    c.rect(56,38,16,19,'B');c.rect(58,39,12,4,'H');line(c,[(71,42),(76,42),(76,52),(71,52)],'B',3)
    d=round(2*sin(t*2*pi));line(c,[(64,35),(61,30+d),(65,25+d)],'N',2);c.outline();return c


def frame_lunch(f,n):
    c=Canvas();t=f/n
    # Midday clock and a substantial plate of food.
    x,y=40,17
    for r,col in ((14,'N'),(11,'W')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    line(c,[(40,17),(40,8)],'D',2);line(c,[(40,17),(42,10)],'D',3);c.rect(39,16,3,3,'R')
    c.rect(5,37,70,37,'T');poly(c,[(16,50),(26,40),(54,40),(64,50),(64,62),(54,71),(26,71),(16,62)],'W')
    poly(c,[(27,50),(36,44),(48,47),(53,56),(45,64),(31,62)],'r');line(c,[(31,49),(39,59)],'H',2);line(c,[(40,48),(48,58)],'H',2)
    c.rect(23,55,7,5,'G');c.rect(48,57,7,5,'G');c.rect(30,65,6,3,'Y');c.rect(40,65,6,3,'Y')
    line(c,[(9,46),(9,68)],'N',3);line(c,[(71,46),(71,68)],'N',3)
    d=round(2*sin(t*2*pi));line(c,[(40,42),(38,36+d),(41,32+d)],'N',2);c.outline();return c


def frame_dinner(f,n):
    c=Canvas();t=f/n
    # Evening sky and a warm dinner served at a table.
    c.rect(22,4,36,26,'D');poly(c,[(43,8),(37,13),(37,20),(43,24),(49,21),(43,19),(41,14)],'L');c.rect(27,10,2,2,'W');c.rect(52,8,2,2,'W');c.rect(26,22,2,2,'W');c.rect(39,4,3,26,'N')
    c.rect(5,41,70,32,'T');poly(c,[(8,54),(15,47),(34,47),(41,54),(36,66),(13,66)],'W');c.rect(17,52,14,9,'O');c.rect(20,54,8,4,'R')
    poly(c,[(45,53),(52,46),(70,46),(75,53),(70,66),(49,66)],'W');c.rect(53,53,13,9,'G');c.rect(57,55,8,4,'Y')
    c.rect(37,34,6,20,'W');d=round(2*sin(t*2*pi));poly(c,[(40,24+d),(35,31),(37,35),(43,35),(45,31)],'Y');c.rect(39,30,3,4,'O');c.outline();return c


def frame_meal(f,n):
    c=Canvas();t=f/n
    # A complete place setting includes a main dish, drink and cutlery.
    c.rect(5,5,70,70,'T');x,y=38,42
    for r,col in ((25,'N'),(22,'W'),(18,'L')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    poly(c,[(25,36),(34,30),(44,30),(51,37),(48,48),(36,53),(25,47)],'r');line(c,[(30,34),(40,45)],'H',2);line(c,[(38,33),(47,43)],'H',2)
    for x,y in ((24,49),(33,56),(46,53)):c.rect(x,y,7,5,'G')
    c.rect(60,8,12,18,'C');c.rect(62,17,8,7,'B');c.rect(63,10,2,13,'W')
    line(c,[(11,30),(11,67)],'N',3);c.rect(8,26,2,9,'W');c.rect(12,26,2,9,'W');line(c,[(67,35),(67,67)],'N',4)
    d=round(2*sin(t*2*pi));line(c,[(39,29),(37,22+d),(40,16+d)],'N',2);c.outline();return c


def frame_snack(f,n):
    c=Canvas();t=f/n
    # A small between-meal portion: fruit and two crackers in a compact lunchbox.
    c.rect(8,17,64,55,'B');c.rect(12,21,56,47,'L');c.rect(39,21,4,47,'b');c.rect(8,12,64,6,'C')
    poly(c,[(17,39),(23,33),(30,35),(36,40),(35,51),(29,58),(22,58),(16,51)],'R');line(c,[(26,35),(27,28)],'H',3);c.rect(28,28,7,4,'G');c.rect(19,40,4,5,'M')
    for x,y in ((47,30),(49,47)):
        c.rect(x,y,15,15,'T');c.rect(x+2,y+2,11,11,'Y');c.rect(x+4,y+4,2,2,'H');c.rect(x+9,y+8,2,2,'H')
    d=round(2*sin(t*2*pi));c.rect(31,8+d,18,4,'N');c.outline();return c


def frame_dessert(f,n):
    c=Canvas();t=f/n
    # A small plated dessert has a custard base, caramel topping and fruit garnish.
    poly(c,[(7,61),(19,53),(61,53),(73,61),(62,72),(18,72)],'N');poly(c,[(12,61),(22,57),(58,57),(68,61),(58,68),(22,68)],'W')
    poly(c,[(26,32),(54,32),(63,60),(17,60)],'Y');poly(c,[(26,32),(34,26),(46,26),(54,32),(46,38),(34,38)],'H');poly(c,[(26,33),(34,39),(46,39),(54,33),(57,44),(50,43),(48,50),(43,42),(32,44),(29,40),(23,42)],'T')
    c.rect(32,45,5,11,'L');poly(c,[(35,24),(35,17),(40,13),(47,17),(47,24),(41,28)],'R');line(c,[(41,15),(46,7)],'G',2)
    d=round(2*sin(t*2*pi));line(c,[(65,50),(72,28+d)],'N',5);c.outline();return c


def frame_food(f,n):
    c=Canvas();t=f/n
    # A grocery basket combines distinct edible food groups.
    poly(c,[(8,37),(13,24),(26,18),(36,25),(37,43),(28,54),(17,52)],'T');line(c,[(15,29),(22,24)],'L',3);line(c,[(20,37),(27,32)],'L',3)
    poly(c,[(30,30),(39,25),(48,29),(53,38),(49,49),(34,49)],'R');c.rect(40,18,4,9,'H');c.rect(44,18,7,4,'G')
    c.rect(55,16,15,34,'W');poly(c,[(55,16),(60,9),(66,9),(70,16)],'C');c.rect(57,29,11,13,'B')
    poly(c,[(5,47),(75,47),(65,73),(15,73)],'O');c.rect(5,47,70,6,'T')
    for x in range(17,66,8):c.rect(x,54,3,15,'H')
    d=round(2*sin(t*2*pi));line(c,[(17,46),(17,31),(27,18-d),(47,18-d),(62,31),(62,46)],'H',3);c.outline();return c


def frame_chip(f,n):
    c=Canvas();t=f/n
    # British English food sense: a portion of golden rectangular potato chips.
    for i,(x,y) in enumerate(((15,14),(25,9),(35,17),(45,8),(55,15),(63,21),(20,28),(42,25))):
        d=round(2*sin(t*2*pi+i)) if i==3 else 0;poly(c,[(x,y+d),(x+8,y+d),(x+11,y+38+d),(x+3,y+38+d)],'Y');line(c,[(x+7,y+3+d),(x+10,y+35+d)],'y',2);line(c,[(x+2,y+4+d),(x+5,y+29+d)],'L',2)
    poly(c,[(10,35),(27,42),(53,42),(70,35),(62,72),(18,72)],'R');poly(c,[(10,35),(27,42),(27,72),(18,72)],'r');c.rect(34,49,12,11,'Y');c.outline();return c

FOOD_OCCASIONS={
 'breakfast':(frame_breakfast,'A sunrise window accompanies toast, egg and a hot morning drink.'),
 'lunch':(frame_lunch,'A midday clock accompanies a substantial plate of food.'),
 'dinner':(frame_dinner,'An evening window and candle accompany two warm dinner plates.'),
 'meal':(frame_meal,'A complete place setting contains a main dish, drink and cutlery.'),
 'snack':(frame_snack,'A compact lunchbox contains fruit and two crackers for a small snack.'),
 'dessert':(frame_dessert,'A small plated caramel custard with a fruit garnish represents dessert.'),
 'food':(frame_food,'A basket contains bread, fruit and milk as different food groups.'),
 'chip':(frame_chip,'A carton contains golden rectangular potato chips; British English food sense.'),
}
