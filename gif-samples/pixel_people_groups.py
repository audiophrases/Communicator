"""Individually authored concepts of people, groups and membership. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_crowd(f,n):
    c=Canvas();t=f/n
    # A dense crowd fills the scene in overlapping rows.
    for i,(x,y) in enumerate(((12,8),(30,5),(48,8),(66,5),(20,28),(40,25),(60,28),(10,49),(30,46),(50,49),(70,46))):
        skin=('S','E','S')[i%3];hair=('H','h','A')[i%3];col=('B','G','P','O','C')[i%5]
        d=round(2*sin(t*2*pi+i));y+=d
        c.rect(x-7,y,15,15,skin);c.rect(x-7,y,15,5,hair);c.rect(x-4,y+8,3,3,'K');c.rect(x+3,y+8,3,3,'K');c.rect(x-9,y+15,19,17,col)
    c.outline();return c


def frame_group(f,n):
    c=Canvas();t=f/n
    # A small group gathers around a shared circular table.
    for x,y,col,skin,hair in ((15,7,'B','E','h'),(49,7,'G','S','A'),(6,42,'P','S','H'),(59,42,'O','E','h')):
        c.rect(x,y,16,15,skin);c.rect(x,y,16,5,hair);c.rect(x+4,y+8,3,3,'K');c.rect(x+10,y+8,3,3,'K');c.rect(x-3,y+15,22,18,col)
    poly(c,[(22,32),(57,32),(67,44),(57,57),(22,57),(12,44)],'T');c.rect(25,38,28,12,'W')
    d=round(4*sin(t*2*pi));line(c,[(29,24),(36,35),(38+d,42)],'E',4);line(c,[(53,24),(49,35),(44,43)],'S',4)
    c.outline();return c


def frame_member(f,n):
    c=Canvas();t=f/n
    # One identified member belongs to a club whose other members share the same badge.
    for i,x in enumerate((16,40,64)):
        c.rect(x-8,20,17,17,'E' if i==1 else 'S');c.rect(x-8,20,17,5,('H','h','A')[i]);c.rect(x-4,29,3,3,'K');c.rect(x+3,29,3,3,'K');c.rect(x-11,37,23,30,'B');c.rect(x-3,44,7,8,'Y')
    d=round(2*sin(t*2*pi));line(c,[(26-d,17),(54+d,17),(54+d,70),(26-d,70),(26-d,17)],'O',2)
    poly(c,[(35,4),(45,4),(45,9),(50,9),(40,18),(30,9),(35,9)],'O')
    c.outline();return c


def frame_people(f,n):
    c=Canvas();t=f/n
    # Four distinct people stand together, with different ages and appearances.
    for i,(x,y,col,skin,hair) in enumerate(((12,12,'B','E','h'),(31,20,'P','S','A'),(49,8,'G','S','N'),(68,25,'O','E','H'))):
        c.rect(x-7,y,15,17,skin);c.rect(x-7,y,15,5,hair);c.rect(x-4,y+9,3,3,'K');c.rect(x+3,y+9,3,3,'K');c.rect(x-8,y+17,17,23,col)
        line(c,[(x-4,y+40),(x-4,73)],'D',5);line(c,[(x+4,y+40),(x+4,73)],'D',5)
        d=round(2*sin(t*2*pi+i));line(c,[(x+7,y+20),(x+10,y+32+d)],skin,3)
    c.outline();return c


def frame_person(f,n):
    c=Canvas();t=f/n
    # One full-body human figure, presented neutrally without a profession or role.
    poly(c,[(28,6),(52,6),(60,15),(60,31),(51,40),(29,40),(20,31),(20,15)],'E');c.rect(24,6,32,7,'h')
    c.rect(30,22,5,4,'K');c.rect(45,22,5,4,'K');line(c,[(32,32),(40,35),(48,32)],'K',2)
    c.rect(25,40,30,19,'C');d=round(2*sin(t*2*pi));line(c,[(27,44),(17,56+d)],'E',6);line(c,[(53,44),(63,56-d)],'E',6)
    line(c,[(32,59),(31,72)],'D',8);line(c,[(48,59),(49,72)],'D',8);c.rect(25,72,12,4,'K');c.rect(44,72,12,4,'K')
    c.outline();return c


def frame_individual(f,n):
    c=Canvas();t=f/n
    # One individual is singled out from a collection without erasing the other members.
    for x,y in ((16,9),(64,9),(16,47),(64,47)):
        c.rect(x-6,y,13,13,'N');c.rect(x-7,y+13,15,15,'n')
    poly(c,[(33,17),(47,17),(53,24),(53,35),(47,42),(33,42),(27,35),(27,24)],'S');c.rect(30,17,20,6,'H');c.rect(34,28,3,3,'K');c.rect(43,28,3,3,'K');c.rect(27,42,26,27,'G')
    d=round(2*sin(t*2*pi));line(c,[(24-d,13),(56+d,13),(56+d,72),(24-d,72),(24-d,13)],'O',2)
    c.outline();return c


def frame_human(f,n):
    c=Canvas();t=f/n
    # Human, animal and robot are contrasted; the human is explicitly indicated.
    c.rect(7,18,18,18,'S');c.rect(7,18,18,5,'H');c.rect(11,27,3,3,'K');c.rect(19,27,3,3,'K');c.rect(5,36,22,20,'B');line(c,[(11,56),(10,72)],'D',5);line(c,[(21,56),(22,72)],'D',5)
    c.rect(34,32,15,14,'T');poly(c,[(34,32),(34,22),(40,29),(49,22),(49,32)],'H');c.rect(37,36,3,3,'K');c.rect(44,36,3,3,'K');c.rect(32,46,19,20,'T');line(c,[(49,56),(56,48)],'H',3)
    c.rect(60,22,15,17,'N');c.rect(63,27,3,3,'B');c.rect(69,27,3,3,'B');c.rect(60,39,15,25,'D');c.rect(66,43,4,8,'C');c.rect(66,17,3,5,'N')
    d=round(2*sin(t*2*pi));poly(c,[(11,3+d),(21,3+d),(21,8+d),(26,8+d),(16,17+d),(6,8+d),(11,8+d)],'O')
    c.outline();return c


def frame_everyone(f,n):
    c=Canvas();t=f/n
    # Every person in a group receives a positive participation check.
    for i,(x,y) in enumerate(((13,11),(40,11),(67,11),(13,46),(40,46),(67,46))):
        skin='E' if i%2 else 'S';c.rect(x-7,y,15,13,skin);c.rect(x-7,y,15,4,('H','h','A')[i%3]);c.rect(x-4,y+7,3,3,'K');c.rect(x+3,y+7,3,3,'K');c.rect(x-9,y+13,19,17,('B','G','P')[i%3])
        if i<=int(t*7):line(c,[(x+3,y+20),(x+7,y+24),(x+13,y+15)],'Y',3)
    c.outline();return c

PEOPLE_GROUPS={
 'crowd':(frame_crowd,'A dense crowd fills the scene in overlapping rows.'),
 'group':(frame_group,'A small group gathers around a shared table.'),
 'member':(frame_member,'One member of a club is highlighted among people wearing its shared badge.'),
 'people':(frame_people,'Four distinct human figures stand together.'),
 'person':(frame_person,'A single neutral full-body human figure.'),
 'individual':(frame_individual,'One individual is singled out from a collection of people.'),
 'human':(frame_human,'A human is explicitly distinguished from an animal and a robot.'),
 'everyone':(frame_everyone,'Every person in a group receives a participation check.'),
}
