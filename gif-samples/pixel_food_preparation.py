"""Individually drawn food preparation and dietary concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_recipe(f,n):
    c=Canvas();t=f/n
    # An illustrated recipe shows ingredients, ordered preparation steps and the resulting cake.
    c.rect(8,5,64,70,'N');c.rect(12,9,56,62,'W');c.rect(17,14,32,4,'B');c.rect(17,21,17,3,'N')
    for i,y in enumerate((28,42,56)):
        c.rect(17,y,10,10,'C');c.rect(32,y+1,28,2,'N');c.rect(32,y+6,21,2,'N')
        if t>.12+i*.24:line(c,[(18,y+5),(21,y+8),(26,y+1)],'G',2)
    poly(c,[(50,10),(57,7),(64,11),(64,20),(50,20)],'T');c.rect(50,11,14,4,'M');c.rect(55,7,4,3,'R')
    c.outline();return c


def frame_mixture(f,n):
    c=Canvas();t=f/n
    # Two initially distinct ingredients combine into a uniform mixture in a transparent bowl.
    poly(c,[(7,35),(18,26),(62,26),(73,35),(68,57),(55,71),(25,71),(12,57)],'N');poly(c,[(11,35),(20,30),(60,30),(69,35),(59,45),(21,45)],'L')
    p=min(1,t*1.6);d=round(8*sin(t*4*pi));
    if p<.65:
        poly(c,[(15,35),(27,31),(40+d,35),(38,42),(22,44)],'Y');poly(c,[(40+d,35),(54,31),(65,35),(58,44),(40,43)],'R')
    else:
        poly(c,[(14,35),(25,31),(56,31),(66,35),(58,44),(22,44)],'O');line(c,[(25,37),(37+d,34),(55,38),(43,42),(33,39)],'T',2)
    poly(c,[(7,39),(23,48),(57,48),(73,39),(68,57),(55,71),(25,71),(12,57)],'C');c.rect(16,49,5,9,'W');c.rect(27,66,26,4,'B');line(c,[(40+d,37),(62,5)],'H',5)
    c.outline();return c


def frame_serve(f,n):
    c=Canvas();t=f/n
    # A hand carries a tray of prepared food to a waiting place setting.
    c.rect(47,51,28,5,'T');c.rect(50,56,4,18,'H');c.rect(68,56,4,18,'H');c.rect(54,48,16,3,'W')
    x=8+round(29*min(1,t*1.65));y=43
    c.rect(x,y,34,4,'N');poly(c,[(x+4,y-2),(x+8,y-13),(x+17,y-18),(x+26,y-13),(x+30,y-2)],'W');c.rect(x+14,y-21,6,4,'D');c.rect(x+10,y-12,4,7,'N')
    poly(c,[(2,63),(x+3,49),(x+10,47),(x+18,47),(x+18,52),(x+9,55),(15,70),(2,70)],'E');c.rect(2,63,12,10,'B')
    c.outline();return c


def frame_fresh(f,n):
    c=Canvas();t=f/n
    # Crisp leafy produce is shown immediately after harvest, with visible water droplets.
    poly(c,[(38,71),(32,49),(19,57),(9,45),(12,33),(5,23),(15,13),(27,18),(33,7),(45,5),(54,15),(67,11),(75,25),(69,39),(73,50),(59,61),(47,53),(42,71)],'G')
    poly(c,[(38,70),(36,41),(25,23),(33,16),(40,30),(45,10),(52,22),(46,42),(61,28),(68,32),(51,53),(43,71)],'C');line(c,[(40,70),(40,40),(43,15)],'g',3);line(c,[(40,49),(22,32),(15,30)],'g',2);line(c,[(41,54),(59,40),(66,35)],'g',2)
    for i,(x,y) in enumerate(((17,23),(57,21),(27,48))):
        d=round(2*sin(t*2*pi+i));poly(c,[(x,y-6+d),(x-4,y+d),(x-3,y+4+d),(x+3,y+4+d),(x+4,y+d)],'B');c.rect(x-1,y-1+d,2,2,'W')
    c.outline();return c


def frame_frozen(f,n):
    c=Canvas();t=f/n
    # A recognizable strawberry is enclosed in a translucent ice block with frost crystals.
    poly(c,[(10,16),(53,7),(72,22),(72,61),(29,73),(10,56)],'B');poly(c,[(13,18),(53,10),(68,23),(29,34)],'W');poly(c,[(13,21),(29,36),(29,69),(13,55)],'C');poly(c,[(32,36),(68,25),(68,59),(32,69)],'C')
    poly(c,[(38,32),(48,29),(61,32),(63,41),(56,52),(49,60),(39,50),(35,40)],'R');poly(c,[(37,32),(43,25),(49,30),(56,24),(62,31),(50,35)],'G');c.rect(43,38,2,3,'Y');c.rect(54,40,2,3,'Y');c.rect(48,49,2,3,'Y')
    for i,(x,y) in enumerate(((17,28),(60,16),(22,58))):
        r=4+round(sin(t*2*pi+i));line(c,[(x-r,y),(x+r,y)],'W',1);line(c,[(x,y-r),(x,y+r)],'W',1);line(c,[(x-r,y-r),(x+r,y+r)],'W',1);line(c,[(x-r,y+r),(x+r,y-r)],'W',1)
    c.outline();return c


def frame_gluten_free(f,n):
    c=Canvas();t=f/n
    # The conventional crossed-grain symbol indicates food without gluten.
    x,y=40,39
    for r,col in ((34,'R'),(29,'W')):poly(c,[(x+round(r*cos(i*pi/24)),y+round(r*sin(i*pi/24))) for i in range(48)],col)
    line(c,[(40,63),(40,16)],'H',3)
    for i in range(5):
        yy=20+i*7;poly(c,[(40,yy+7),(30,yy+2),(29,yy-3),(36,yy),(40,yy+4)],'Y');poly(c,[(40,yy+7),(50,yy+2),(51,yy-3),(44,yy),(40,yy+4)],'y')
    line(c,[(17,16),(63,62)],'R',6)
    d=round(2*sin(t*2*pi));line(c,[(57,67+d),(62,72+d),(73,60+d)],'G',3);c.outline();return c


def frame_vegetarian(f,n):
    c=Canvas();t=f/n
    # A vegetarian meal is contrasted with an excluded meat portion.
    c.rect(5,6,43,58,'N');c.rect(8,9,37,52,'W');poly(c,[(12,33),(10,24),(17,18),(25,23),(31,16),(39,23),(42,33),(36,44),(20,47)],'G');poly(c,[(18,34),(25,29),(32,33),(32,42),(24,49),(17,41)],'O');c.rect(32,34,7,9,'R');c.rect(19,48,19,7,'Y')
    c.rect(52,12,23,39,'W');poly(c,[(55,25),(59,19),(68,20),(73,28),(69,39),(60,40),(55,34)],'r');line(c,[(57,23),(71,40)],'R',3);line(c,[(71,23),(57,40)],'R',3)
    d=round(2*sin(t*2*pi));line(c,[(14,68),(23,74),(39,61+d)],'G',4);c.outline();return c


def frame_diet(f,n):
    c=Canvas();t=f/n
    # A weekly eating plan depicts varied foods and repeated meal choices, not weight loss.
    c.rect(6,7,68,66,'N');c.rect(10,12,60,57,'W');c.rect(10,12,60,9,'B');c.rect(17,4,5,12,'D');c.rect(58,4,5,12,'D')
    for i in range(6):
        x=14+(i%3)*18;y=26+(i//3)*21;c.rect(x,y,16,17,'L');col=('G','R','Y','O','G','B')[i]
        if i%3==0:poly(c,[(x+3,y+5),(x+7,y+2),(x+13,y+6),(x+10,y+13),(x+4,y+11)],col)
        elif i%3==1:c.rect(x+4,y+4,8,9,col);c.rect(x+7,y+2,3,3,'G')
        else:poly(c,[(x+3,y+4),(x+12,y+4),(x+10,y+13),(x+5,y+13)],col)
        if t>.08+i*.13:line(c,[(x+9,y+13),(x+12,y+16),(x+16,y+9)],'G',2)
    c.outline();return c

FOOD_PREPARATION={
 'recipe':(frame_recipe,'An illustrated recipe page lists ordered preparation steps and the resulting cake.'),
 'mixture':(frame_mixture,'Two different ingredients gradually combine into a uniform mixture.'),
 'serve':(frame_serve,'A hand carries a covered tray of prepared food to a waiting table.'),
 'fresh':(frame_fresh,'Crisp recently harvested leafy greens have visible water droplets.'),
 'frozen':(frame_frozen,'A strawberry is enclosed in an ice block surrounded by frost crystals.'),
 'gluten-free':(frame_gluten_free,'A crossed-grain symbol represents food without gluten.'),
 'vegetarian':(frame_vegetarian,'A meal of vegetables and grains is accepted while a meat portion is excluded.'),
 'diet':(frame_diet,'A weekly eating plan contains a variety of foods and planned meals.'),
}
