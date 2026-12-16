"""Individually authored public communication and civic participation scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_announcement(f,n):
    c=Canvas();t=f/n
    c.rect(6,7,43,60,'T');c.rect(10,11,35,52,'W');c.rect(15,16,25,9,'B');c.rect(15,31,25,3,'N');c.rect(15,38,19,3,'N');c.rect(15,45,24,3,'N');c.rect(15,52,16,3,'N');c.rect(21,8,7,7,'R');c.rect(50,45,20,28,'P');c.rect(52,26,16,19,'S');c.rect(52,26,16,5,'H');c.rect(54,34,3,3,'D');d=round(4*sin(t*2*pi));line(c,[(51,50),(45,42),(40,21+d)],'S',4);c.outline();return c


def frame_headline(f,n):
    c=Canvas();t=f/n
    c.rect(9,8,62,64,'W');c.rect(14,13,52,6,'D');c.rect(14,22,52,14,'Y');c.rect(17,25,45,4,'D');c.rect(17,31,32,2,'D');c.rect(14,42,23,23,'C');poly(c,[(15,63),(23,49),(28,56),(35,46),(35,63)],'G')
    for y in range(42,66,5):c.rect(42,y,24,2,'N')
    d=round(2*sin(t*2*pi));line(c,[(7+d,22),(7+d,36)],'O',3);line(c,[(73-d,22),(73-d,36)],'O',3);c.outline();return c


def frame_media(f,n):
    c=Canvas();t=f/n
    # News appears through print, broadcast and digital channels.
    c.rect(5,7,32,28,'D');c.rect(8,10,26,20,'C');c.rect(14,13,9,9,'E');c.rect(14,13,9,3,'H');c.rect(12,22,13,8,'B');c.rect(9,27,24,3,'W');c.rect(16,35,10,4,'N');c.rect(43,7,31,32,'W');c.rect(47,11,23,4,'D');c.rect(47,18,10,9,'C');c.rect(60,18,10,2,'N');c.rect(60,23,10,2,'N');c.rect(47,30,23,3,'N');c.rect(9,45,23,28,'T');c.rect(12,49,17,12,'K');c.rect(14,51,13,8,'N');c.rect(12,65,11,5,'D');c.rect(25,65,4,4,'Y');c.rect(48,44,21,29,'D');c.rect(51,48,15,20,'W');c.rect(53,50,11,6,'B');c.rect(53,59,11,2,'N');c.rect(53,63,8,2,'N');k=int(t*4)%4;x,y=((5,7),(43,7),(9,45),(48,44))[k];c.rect(x,y,5,5,'O');c.outline();return c


def frame_issue(f,n):
    c=Canvas();t=f/n
    # A specific community problem is highlighted on a meeting agenda.
    c.rect(8,7,46,66,'W');c.rect(8,7,46,8,'B');c.rect(14,21,34,4,'N');c.rect(14,29,30,3,'N');c.rect(12,37,38,22,'Y');c.rect(16,41,30,3,'D');c.rect(16,48,25,3,'D');c.rect(16,55,18,2,'N');c.rect(14,64,32,3,'N');d=round(3*sin(t*2*pi));poly(c,[(72,42+d),(61,42+d),(61,37+d),(51,48+d),(61,59+d),(61,54+d),(72,54+d)],'O');c.outline();return c


def frame_protest(f,n):
    c=Canvas();t=f/n
    # A peaceful public demonstration uses placards, without aggression.
    for i,(x,col,skin) in enumerate(((15,'B','E'),(40,'G','S'),(65,'P','E'))):
        d=round(3*sin(t*2*pi+i));c.rect(x-11,7+d,22,21,'W');c.rect(x-8,12+d,16,3,'D');c.rect(x-8,18+d,12,2,'N');c.rect(x-1,28+d,3,22,'T');c.rect(x-6,34,13,15,skin);c.rect(x-6,34,13,4,'H');c.rect(x-9,49,19,16,col);c.rect(x-7,65,6,8,'D');c.rect(x+2,65,6,8,'D');line(c,[(x+7,51),(x+10,45),(x+2,42+d)],skin,3)
    c.outline();return c


def frame_identity(f,n):
    c=Canvas();t=f/n
    # A person's portrait is matched with the portrait on their identification card.
    c.rect(6,9,68,34,'W');c.rect(6,9,68,6,'B');c.rect(11,19,23,20,'L');c.rect(18,20,10,10,'E');c.rect(18,20,10,3,'h');c.rect(15,30,16,9,'G');c.rect(39,20,29,3,'D');c.rect(39,27,23,2,'N');c.rect(39,33,26,2,'N');c.rect(14,47,19,17,'E');c.rect(14,47,19,5,'h');c.rect(10,64,27,9,'G');d=round(3*sin(t*2*pi));line(c,[(31,43+d),(40,49),(49,43+d)],'O',2);line(c,[(49,59),(55,65),(67,52)],'G',4);c.outline();return c


def frame_security(f,n):
    c=Canvas();t=f/n
    # A protective shield stands between a home and approaching danger.
    c.rect(10,38,28,30,'B');poly(c,[(7,38),(24,24),(41,38)],'R');c.rect(20,54,9,14,'H');c.rect(13,43,7,7,'W');c.rect(50,11,20,9,'N');c.rect(55,20,10,5,'D');d=round(4*sin(t*pi));poly(c,[(42,19),(59,24),(59,42+d),(53,53+d),(42,61+d),(31,53+d),(25,42+d),(25,24)],'G');line(c,[(42,24),(42,55+d)],'g',2);line(c,[(32,39),(39,46),(52,32)],'W',4);c.outline();return c


def frame_guard(f,n):
    c=Canvas();t=f/n
    # A security guard monitors the entrance to a building.
    c.rect(46,8,27,65,'N');c.rect(51,15,17,58,'C');c.rect(51,15,17,4,'D');c.rect(54,42,3,5,'T');c.rect(14,12,23,21,'E');c.rect(11,10,29,7,'B');c.rect(16,7,19,6,'B');c.rect(18,11,14,2,'Y');d=round(3*sin(t*2*pi));c.rect(19+d,23,3,3,'D');c.rect(29+d,23,3,3,'D');c.rect(11,33,29,27,'B');c.rect(29,38,6,6,'Y');c.rect(15,60,9,13,'D');c.rect(28,60,9,13,'D');line(c,[(39,38),(44,48),(43,57)],'E',4);c.rect(7,40,8,16,'D');c.rect(9,34,2,7,'D');c.outline();return c

SOCIETY_MEDIA={
 'announcement':(frame_announcement,'A public notice is displayed on a board and pointed out to its audience.'),
 'headline':(frame_headline,'A prominent newspaper headline is highlighted above the article.'),
 'media':(frame_media,'Television, newspaper, radio and phone represent several media channels.'),
 'issue':(frame_issue,'A particular issue is highlighted on a meeting agenda.'),
 'protest':(frame_protest,'People participate in a peaceful public demonstration with placards.'),
 'identity':(frame_identity,'A person is matched to the portrait on an identification document.'),
 'security':(frame_security,'A protective shield represents security for a home.'),
 'guard':(frame_guard,'A uniformed security guard monitors an entrance.'),
}
