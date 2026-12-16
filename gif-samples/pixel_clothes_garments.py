"""Individually drawn garments and clothing activities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cap(f,n):
    c=Canvas();t=f/n
    # A baseball cap has a rounded crown, stitched panels and a projecting curved visor.
    d=round(3*sin(t*2*pi));poly(c,[(9,46),(12,29),(24,17),(39,13),(54,19),(63,31),(64,48),(46,56),(20,54)],'B');poly(c,[(39,13),(54,19),(63,31),(64,48),(46,56),(42,35)],'b');line(c,[(39,16),(26,25),(22,46)],'C',2);line(c,[(39,16),(46,29),(48,49)],'N',2);c.rect(35,10,8,6,'b');poly(c,[(44,47),(63,43),(72,47+d),(76,54+d),(65,61+d),(47,62+d),(32,55)],'b');line(c,[(39,54),(53,57+d),(69,53+d)],'C',2);c.outline();return c


def frame_suit(f,n):
    c=Canvas();t=f/n
    # Matching formal jacket and trousers, with shirt, lapels and jacket buttons.
    poly(c,[(18,9),(30,5),(49,5),(62,9),(72,28),(63,49),(55,44),(57,74),(42,74),(40,49),(37,74),(22,74),(24,44),(17,49),(8,28)],'D');poly(c,[(25,8),(33,5),(47,5),(55,8),(50,28),(40,39),(30,27)],'W');poly(c,[(36,9),(44,9),(42,15),(45,27),(40,33),(35,27),(38,15)],'R');poly(c,[(30,6),(23,19),(31,25),(28,31),(40,45),(35,23)],'N');poly(c,[(50,6),(57,19),(49,25),(52,31),(40,45),(45,23)],'N');c.rect(38,42,4,4,'T');c.rect(38,51,4,4,'T');c.rect(48,22,8,3,'W');c.rect(24,36,9,3,'n');c.rect(47,36,9,3,'n');line(c,[(26,58),(27,71)],'n',2);line(c,[(51,58),(51,71)],'n',2);d=round(3*sin(t*pi));line(c,[(12+d,29),(17+d,19)],'N',2);line(c,[(49+d,58),(49+d,69)],'N',1);c.outline();return c


def frame_tie(f,n):
    c=Canvas();t=f/n
    # A necktie hangs from a shirt collar, with its knot and pointed end clearly visible.
    poly(c,[(7,19),(25,9),(55,9),(73,19),(67,38),(58,29),(58,74),(22,74),(22,29),(13,38)],'W');poly(c,[(25,9),(40,21),(29,31),(20,17)],'N');poly(c,[(55,9),(40,21),(51,31),(60,17)],'N');poly(c,[(34,22),(46,22),(45,31),(40,35),(35,31)],'R');d=round(3*sin(t*2*pi));poly(c,[(36,32),(44,32),(49+d,61),(40+d,72),(31+d,61)],'R');line(c,[(35,43),(46,39)],'O',3);line(c,[(34+d,55),(47+d,50)],'O',3);line(c,[(35+d,64),(48+d,59)],'O',2);c.outline();return c


def frame_underwear(f,n):
    c=Canvas();t=f/n
    # Everyday briefs shown separately, with waistband and leg openings.
    poly(c,[(10,19),(70,19),(68,40),(58,46),(49,62),(31,62),(22,46),(12,40)],'C');c.rect(10,15,60,10,'B');line(c,[(13,27),(25,30),(32,38),(34,48)],'b',2);line(c,[(67,27),(55,30),(48,38),(46,48)],'b',2);poly(c,[(34,43),(46,43),(49,59),(31,59)],'W');d=round(4*sin(t*pi));c.rect(19+d,18,18,3,'W');c.outline();return c


def frame_costume(f,n):
    c=Canvas();t=f/n
    # A person wears a playful wizard fancy-dress costume with hat, cape and star wand.
    d=round(3*sin(t*2*pi));poly(c,[(27,35),(48,35),(64+d,70),(15-d,70)],'P');poly(c,[(30,37),(39,50),(48,37),(51,68),(28,68)],'B');c.rect(32,23,17,17,'S');c.rect(35,29,3,3,'K');c.rect(44,29,3,3,'K');line(c,[(37,36),(43,36)],'H',1);poly(c,[(19,24),(27,19),(39,3),(50,19),(59,24),(53,29),(25,29)],'P');c.rect(27,20,25,5,'Y');c.rect(37,19,6,6,'O');line(c,[(49,43),(59,49),(65,37+d)],'S',5);line(c,[(65,40+d),(70,19+d)],'H',3);poly(c,[(70,10+d),(72,16+d),(77,17+d),(73,21+d),(74,27+d),(69,23+d),(64,26+d),(65,20+d),(61,16+d),(67,15+d)],'Y');c.rect(28,70,10,5,'D');c.rect(43,70,10,5,'D');c.outline();return c


def frame_clothing(f,n):
    c=Canvas();t=f/n
    # A shirt, trousers and a skirt together represent clothing as a category.
    poly(c,[(8,12),(21,6),(30,10),(39,6),(51,12),(55,24),(45,29),(41,22),(41,43),(19,43),(19,22),(15,29),(5,24)],'R');line(c,[(21,7),(30,16),(39,7)],'L',2);c.rect(25,23,9,8,'r');poly(c,[(7,48),(32,48),(34,74),(23,74),(20,60),(17,74),(6,74)],'B');c.rect(7,48,25,5,'b');line(c,[(20,54),(20,61)],'C',1);d=round(2*sin(t*2*pi));poly(c,[(48,37),(63,37),(73+d,72),(39-d,72)],'P');c.rect(48,35,15,6,'p');line(c,[(51,43),(47-d,69)],'M',2);line(c,[(59,43),(65+d,69)],'M',2);c.outline();return c


def frame_dressed(f,n):
    c=Canvas();t=f/n
    # A fully dressed person straightens the front of their jacket before leaving.
    c.rect(27,7,26,25,'E');c.rect(27,7,26,7,'h');c.rect(33,18,4,4,'K');c.rect(45,18,4,4,'K');line(c,[(34,27),(40,29),(46,27)],'K',1);poly(c,[(24,32),(34,30),(46,30),(56,32),(62,50),(52,56),(50,50),(50,58),(30,58),(30,50),(28,56),(18,50)],'G');poly(c,[(34,31),(40,38),(46,31),(45,52),(35,52)],'W');c.rect(28,57,11,14,'B');c.rect(41,57,11,14,'B');c.rect(24,69,15,5,'D');c.rect(41,69,15,5,'D');d=round(3*sin(t*2*pi));line(c,[(22,43),(28,50),(35,43+d)],'E',5);line(c,[(58,43),(52,50),(45,43+d)],'E',5);c.outline();return c


def frame_washing(f,n):
    c=Canvas();t=f/n
    # A laundry basket contains crumpled clothes ready to be washed.
    poly(c,[(8,35),(72,35),(65,73),(15,73)],'T');c.rect(5,32,70,7,'H');
    for x in range(17,65,8):c.rect(x,44,4,20,'H')
    c.rect(14,48,52,3,'L');c.rect(16,60,48,3,'L');poly(c,[(13,32),(16,19),(26,12),(37,17),(40,30),(29,35)],'B');poly(c,[(35,32),(37,20),(50,17),(63,23),(66,34)],'R');line(c,[(42,22),(51,26),(59,23)],'r',2);d=round(6*(1-min(1,t*1.5)));poly(c,[(22,13-d),(31,8-d),(40,11-d),(46,19-d),(36,23-d),(24,20-d)],'W');line(c,[(27,14-d),(35,16-d),(40,14-d)],'N',2);c.outline();return c

CLOTHES_GARMENTS={
 'cap':(frame_cap,'A baseball cap has a rounded stitched crown and a projecting curved visor.'),
 'suit':(frame_suit,'A matching formal jacket and trousers with lapels, shirt and buttons.'),
 'tie':(frame_tie,'A patterned necktie hangs from a shirt collar with a visible knot and pointed end.'),
 'underwear':(frame_underwear,'A pair of everyday briefs with a waistband and distinct leg openings.'),
 'costume':(frame_costume,'A person wears a wizard fancy-dress costume with hat, cape and wand.'),
 'clothing':(frame_clothing,'A shirt, trousers and skirt represent different kinds of clothing.'),
 'dressed':(frame_dressed,'A fully clothed person straightens the front of their jacket.'),
 'washing':(frame_washing,'A basket contains crumpled clothes ready to be washed.'),
}
