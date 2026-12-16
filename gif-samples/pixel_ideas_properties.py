"""Individually authored properties, access and organisation concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_access(f,n):
    c=Canvas();t=f/n
    # An authorised card unlocks an entrance and makes the space accessible.
    c.rect(7,8,66,65,'N');c.rect(30,12,39,57,'T');c.rect(34,16,31,53,'L');c.rect(12,30,13,22,'D');c.rect(15,34,7,5,'R' if t<.45 else 'G');u=min(1,t*1.35);x=5+round(8*min(1,u*2));y=53-round(15*min(1,u*2));c.rect(x,y,16,10,'B');c.rect(x+2,y+2,12,2,'W');c.rect(x+2,y+6,4,2,'Y');w=round(31*(1-.82*max(0,(u-.45)/.55)));poly(c,[(34,16),(34+w,16+round((31-w)*.18)),(34+w,69-round((31-w)*.18)),(34,69)],'G');c.rect(30+w,40,3,4,'Y');c.outline();return c


def frame_possession(f,n):
    c=Canvas();t=f/n
    # A personal item bears a matching ownership marker and is held by its owner.
    c.rect(10,9,24,25,'S');c.rect(10,9,24,7,'H');c.rect(16,21,3,3,'D');c.rect(27,21,3,3,'D');c.rect(7,34,30,39,'B');c.rect(15,39,12,12,'W');c.rect(18,42,6,6,'P');d=round(4*sin(t*2*pi));y=31+d;c.rect(43,y,29,32,'G');c.rect(47,y+4,21,24,'g');line(c,[(49,y),(49,y-7),(66,y-7),(66,y)],'H',3);c.rect(54,y+10,12,12,'W');c.rect(57,y+13,6,6,'P');line(c,[(35,42),(42,49),(49,y+1)],'S',5);line(c,[(27,44),(40,44),(54,y+16)],'Y',1);c.outline();return c


def frame_arrangement(f,n):
    c=Canvas();t=f/n
    # Three pieces of furniture are arranged into an orderly room layout.
    c.rect(6,7,68,66,'L');c.rect(6,7,68,5,'T');c.rect(6,68,68,5,'T');c.rect(6,7,5,66,'T');c.rect(69,7,5,66,'T');u=min(1,t*1.35);x=15+round(12*u);y=20+round(13*u);c.rect(x,y,26,13,'B');c.rect(x,y,26,4,'b');c.rect(x,y+4,4,9,'b');c.rect(x+22,y+4,4,9,'b');tx=42-round(7*u);ty=49-round(2*u);c.rect(tx,ty,17,12,'H');c.rect(tx+2,ty+2,13,8,'T');ax=53+round(4*u);ay=23+round(11*u);c.rect(ax,ay,10,13,'G');c.rect(ax,ay,10,3,'g');c.outline();return c


def frame_mess(f,n):
    c=Canvas();t=f/n
    # Scattered books, clothes and paper accumulate on a bedroom floor.
    c.rect(6,7,68,66,'L');c.rect(6,31,68,42,'T');c.rect(9,12,31,23,'B');c.rect(9,12,11,9,'W');c.rect(9,35,3,7,'H');c.rect(37,35,3,7,'H');c.rect(50,12,19,23,'H');c.rect(52,15,15,9,'T');c.rect(52,26,15,7,'T');poly(c,[(13,52),(18,43),(26,45),(30,51),(25,54),(27,65),(14,63),(15,55)],'R');poly(c,[(41,46),(54,41),(59,53),(46,58)],'G');line(c,[(44,47),(54,44)],'W',1);poly(c,[(31,57),(40,54),(45,63),(35,68)],'W');line(c,[(34,60),(39,58),(41,63)],'N',1);d=round(11*min(1,t*1.35));poly(c,[(58,34+d),(68,36+d),(65,45+d),(57,43+d)],'W');c.outline();return c


def frame_condition(f,n):
    c=Canvas();t=f/n
    # The physical condition of an object is assessed by inspecting its wear.
    c.rect(6,8,68,65,'L');poly(c,[(12,33),(19,20),(29,21),(32,34),(40,39),(66,44),(70,53),(66,63),(13,63),(9,54)],'B');poly(c,[(10,54),(69,54),(66,63),(13,63)],'W');line(c,[(18,35),(30,35),(30,40),(39,40)],'N',3);line(c,[(47,44),(43,49),(50,52)],'D',2);line(c,[(24,23),(26,28),(22,32)],'D',2);x=46+round(4*sin(t*2*pi));y=44;line(c,[(x+round(15*cos(a*pi/24)),y+round(15*sin(a*pi/24))) for a in range(49)],'N',3);line(c,[(x+10,y+11),(x+18,y+25)],'H',4);c.outline();return c


def frame_feature(f,n):
    c=Canvas();t=f/n
    # A distinctive feature of a backpack is highlighted: its special side pocket.
    poly(c,[(15,24),(22,16),(49,16),(57,24),(57,68),(15,68)],'B');line(c,[(28,16),(28,8),(43,8),(43,16)],'D',4);c.rect(21,24,30,20,'b');c.rect(23,48,26,15,'C');c.rect(25,49,22,3,'D');c.rect(45,52,3,5,'Y');poly(c,[(57,40),(68,40),(68,63),(57,67)],'G');c.rect(59,42,7,4,'g');d=round(3*sin(t*2*pi));line(c,[(63,34-d),(71,34-d),(74,39-d)],'O',2);line(c,[(73,64+d),(73,71+d),(56,71+d)],'O',2);c.outline();return c


def frame_spot(f,n):
    c=Canvas();t=f/n
    # A single coloured stain is visible on an otherwise clean shirt.
    poly(c,[(27,9),(35,13),(45,13),(53,9),(74,24),(63,39),(56,33),(56,73),(24,73),(24,33),(17,39),(6,24)],'W');line(c,[(27,9),(30,18),(40,23),(50,18),(53,9)],'N',3);poly(c,[(35,42),(41,38),(46,42),(50,48),(46,54),(37,55),(32,50)],'O');d=round(3*sin(t*2*pi));line(c,[(41,27+d),(41,34+d)],'D',2);poly(c,[(36,31+d),(46,31+d),(41,38+d)],'D');c.outline();return c


def frame_source(f,n):
    c=Canvas();t=f/n
    # Water emerges from a natural spring and flows downstream from its source.
    c.rect(6,7,68,66,'L');poly(c,[(6,37),(24,11),(42,29),(56,15),(74,39),(74,73),(6,73)],'G');poly(c,[(7,34),(24,11),(37,25),(24,23)],'N');poly(c,[(21,28),(26,22),(35,24),(40,31),(34,40),(23,39)],'D');poly(c,[(27,35),(36,35),(36,44),(50,47),(54,58),(70,63),(70,73),(54,73),(45,63),(35,56),(27,49)],'B');u=t;pts=[(31,35),(31,44),(44,51),(50,61),(63,68)];k=min(3,int(u*4));q=u*4-k;a,b=pts[k],pts[k+1];x=round(a[0]+(b[0]-a[0])*q);y=round(a[1]+(b[1]-a[1])*q);c.rect(x-2,y-2,5,4,'C');line(c,[(13,19),(21,19),(27,29)],'O',2);poly(c,[(22,27),(29,32),(30,23)],'O');c.outline();return c

IDEAS_PROPERTIES={
 'access':(frame_access,'An authorised card makes an entrance accessible.'),
 'possession':(frame_possession,'A personal object and its owner display matching ownership markers.'),
 'arrangement':(frame_arrangement,'Furniture moves into an organised room arrangement.'),
 'mess':(frame_mess,'Clothes, books and paper accumulate in a disordered room.'),
 'condition':(frame_condition,'A worn shoe is inspected to assess its physical condition.'),
 'feature':(frame_feature,'A distinctive side pocket is highlighted on a backpack.'),
 'spot':(frame_spot,'A coloured stain stands out on a clean shirt.'),
 'source':(frame_source,'Water emerges from a natural spring and flows downstream.'),
}
