"""Individually drawn ingredients and condiments. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_salt(f,n):
    c=Canvas();t=f/n
    # A tilted salt shaker releases fine white crystals through its perforated cap.
    poly(c,[(9,9),(31,5),(48,35),(43,46),(24,55),(15,48),(4,21)],'N');poly(c,[(12,13),(29,10),(43,36),(38,42),(25,49),(19,44),(8,23)],'W');poly(c,[(13,31),(35,22),(43,36),(38,42),(25,49),(19,44)],'L')
    poly(c,[(24,55),(43,46),(50,50),(48,57),(29,66),(23,62)],'D');line(c,[(27,57),(45,49)],'N',3)
    for x,y in ((30,61),(36,58),(43,55)):c.rect(x,y,2,2,'W')
    for i in range(9):x=45+i*3;y=53+int((t*16+i*3)%17);c.rect(x,y,2,2,'W');c.rect(x+2,y,1,2,'N')
    poly(c,[(40,74),(49,68),(57,70),(63,65),(74,74)],'N');poly(c,[(46,74),(56,70),(63,67),(70,74)],'W');c.outline();return c


def frame_sugar(f,n):
    c=Canvas();t=f/n
    # Large recognizable sugar cubes and a spoon of granulated sugar.
    for x,y in ((7,19),(31,11),(19,43)):
        poly(c,[(x,y),(x+18,y-5),(x+29,y+3),(x+29,y+23),(x+11,y+29),(x,y+21)],'N');poly(c,[(x+2,y+2),(x+18,y-2),(x+26,y+4),(x+11,y+9)],'W');poly(c,[(x+2,y+3),(x+11,y+10),(x+11,y+26),(x+2,y+20)],'L');poly(c,[(x+13,y+11),(x+26,y+6),(x+26,y+21),(x+13,y+25)],'W')
        c.rect(x+16,y+14,2,2,'N');c.rect(x+5,y+13,2,2,'W')
    d=round(2*sin(t*2*pi));line(c,[(51,52+d),(72,73)],'D',7);line(c,[(52,51+d),(72,70)],'N',3)
    poly(c,[(43,35+d),(55,32+d),(64,40+d),(64,50+d),(55,59+d),(43,56+d),(37,46+d)],'N');poly(c,[(42,43+d),(48,36+d),(55,37+d),(61,44+d),(57,51+d),(45,52+d)],'W');c.rect(47,41+d,3,2,'L');c.outline();return c


def frame_oil(f,n):
    c=Canvas();t=f/n
    # A clear olive-oil cruet contains translucent golden liquid, with olives beside it.
    c.rect(23,5,16,8,'H');c.rect(25,13,12,16,'N');poly(c,[(25,27),(37,27),(47,35),(49,62),(42,71),(15,71),(8,62),(10,39)],'C')
    poly(c,[(13,44),(24,41),(43,44),(45,61),(40,67),(17,67),(12,61)],'Y');c.rect(16,45,5,15,'L');c.rect(40,47,3,13,'y');c.rect(27,16,3,11,'W')
    for x,y,col in ((58,55,'G'),(67,66,'g'),(53,70,'G')):
        poly(c,[(x-7,y-3),(x-4,y-8),(x+3,y-8),(x+7,y-2),(x+5,y+6),(x,y+8),(x-6,y+4)],col);c.rect(x-3,y-5,4,3,'L')
    d=round(2*sin(t*2*pi));poly(c,[(54,48),(62,37+d),(75,34+d),(70,44+d),(62,49)],'G');line(c,[(57,48),(70,39+d)],'g',2);c.outline();return c


def frame_jam(f,n):
    c=Canvas();t=f/n
    # A strawberry jam jar and a spoon lifting thick red jam.
    c.rect(10,21,43,9,'N');poly(c,[(12,30),(51,30),(55,38),(55,68),(49,74),(14,74),(8,68),(8,38)],'C');c.rect(12,39,39,29,'r');c.rect(15,42,4,20,'M');c.rect(16,45,31,16,'W')
    poly(c,[(25,47),(31,45),(38,48),(38,53),(31,59),(25,53)],'R');c.rect(29,45,7,3,'G')
    d=round(6*min(1,t*1.7));line(c,[(57,35-d),(74,8)],'N',6);poly(c,[(49,30-d),(58,24-d),(66,28-d),(66,37-d),(59,43-d),(50,40-d)],'D');poly(c,[(51,30-d),(57,26-d),(63,29-d),(63,35-d),(59,38-d),(52,36-d)],'R');c.rect(55,28-d,5,2,'M')
    c.outline();return c


def frame_sauce(f,n):
    c=Canvas();t=f/n
    # A gravy boat pours a thick brown sauce onto cooked food.
    poly(c,[(5,25),(13,20),(39,22),(55,15),(49,30),(44,40),(29,48),(15,44),(8,36)],'N');poly(c,[(9,26),(15,23),(39,25),(51,20),(45,30),(31,34),(15,31)],'H');poly(c,[(9,31),(25,37),(43,31),(44,40),(29,48),(15,44)],'W');c.rect(18,48,20,5,'N')
    line(c,[(7,27),(3,27),(3,39),(11,39)],'N',4)
    c.rect(45,29,5+round(2*sin(t*pi)),24,'H');poly(c,[(21,63),(31,53),(59,51),(72,60),(69,68),(57,73),(34,73)],'N');poly(c,[(30,61),(36,55),(45,55),(53,63),(48,68),(36,68)],'Y');poly(c,[(52,56),(62,54),(67,62),(61,68),(53,66)],'T');poly(c,[(38,55),(45,51),(55,54),(59,59),(51,64),(42,61)],'H');c.rect(47,54,6,2,'T');c.outline();return c


def frame_spicy(f,n):
    c=Canvas();t=f/n
    # A red chili pepper and heat rising above it represent spicy food.
    poly(c,[(8,20),(21,15),(35,20),(41,32),(39,45),(48,55),(61,60),(74,55),(67,67),(54,73),(38,70),(25,62),(16,47),(9,36)],'R');poly(c,[(12,32),(22,49),(36,61),(52,65),(74,55),(67,67),(54,73),(38,70),(25,62),(16,47)],'r');line(c,[(16,27),(22,24),(30,28),(32,38)],'M',3)
    poly(c,[(15,20),(14,12),(21,5),(31,6),(26,12),(26,20)],'G')
    for i,x in enumerate((46,58,70)):
        d=round(4*sin(t*2*pi+i));line(c,[(x,44),(x-4,34+d),(x+3,24+d),(x,14)],'O',3)
    c.outline();return c


def frame_sweet(f,n):
    c=Canvas();t=f/n
    # A lollipop, wrapped candy and sugar cube convey the sweet taste.
    x,y=25,26
    for r,col in ((21,'R'),(17,'M'),(13,'W'),(9,'M'),(5,'R')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    c.rect(22,47,6,27,'T');c.rect(23,47,2,27,'L')
    d=round(2*sin(t*2*pi));poly(c,[(44,24),(54,28),(66,28),(75,24),(72,39),(66,35),(54,35),(44,39)],'P');c.rect(53,25,15,13,'M');c.rect(56,28+d,8,3,'L')
    poly(c,[(45,53),(59,48),(71,55),(71,69),(57,75),(45,68)],'N');poly(c,[(47,54),(59,51),(68,55),(57,60)],'W');poly(c,[(47,56),(57,62),(57,72),(47,67)],'L');poly(c,[(59,62),(68,57),(68,67),(59,72)],'W');c.outline();return c


def frame_ingredient(f,n):
    c=Canvas();t=f/n
    # Different ingredients are assembled before a recipe is prepared.
    c.rect(5,5,70,70,'L')
    poly(c,[(10,11),(27,11),(25,18),(29,40),(8,40),(12,18)],'T');c.rect(11,24,15,12,'W');c.rect(16,26,4,7,'Y')
    poly(c,[(41,8),(47,11),(53,23),(51,34),(45,39),(37,35),(34,27),(36,17)],'W');c.rect(38,18,3,8,'N')
    c.rect(59,12,10,7,'H');c.rect(61,19,6,6,'N');c.rect(56,25,16,15,'Y')
    d=round(2*sin(t*2*pi));line(c,[(40,42),(40,49+d)],'O',3);poly(c,[(34,46+d),(46,46+d),(40,54+d)],'O')
    poly(c,[(14,55),(66,55),(59,69),(21,69)],'B');c.rect(14,53,52,5,'C');c.rect(24,66,32,3,'b');c.outline();return c

FOOD_INGREDIENTS={
 'salt':(frame_salt,'A perforated shaker releases fine salt crystals.'),
 'sugar':(frame_sugar,'Several sugar cubes sit beside a spoon of granulated sugar.'),
 'oil':(frame_oil,'A glass cruet contains golden olive oil, with olives beside it.'),
 'jam':(frame_jam,'A strawberry jam jar and a spoon lifting thick jam.'),
 'sauce':(frame_sauce,'A gravy boat pours thick sauce onto a serving of food.'),
 'spicy':(frame_spicy,'A red chili pepper and animated heat lines indicate spicy taste.'),
 'sweet':(frame_sweet,'A lollipop, wrapped candy and sugar cube represent sweet taste.'),
 'ingredient':(frame_ingredient,'Flour, an egg and oil are assembled before mixing in a bowl.'),
}
