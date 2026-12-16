"""Individually drawn reasoning, anticipation and recognition actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_believe(f,n):
    c=Canvas();t=f/n
    # A listener accepts a statement about something not directly visible.
    c.rect(8,40,25,24,'S');c.rect(8,40,25,6,'A');c.rect(14,50,4,3,'K');c.rect(25,50,4,3,'K');c.rect(5,64,31,11,'B');c.rect(48,40,25,24,'E');c.rect(48,40,25,6,'h');d=round(2*sin(t*4*pi));c.rect(54,50+d,4,3,'K');c.rect(65,50+d,4,3,'K');line(c,[(55,58+d),(60,60+d),(67,58+d)],'K',1);c.rect(45,64,31,11,'G');poly(c,[(6,7),(39,7),(44,13),(44,29),(37,34),(23,34),(15,42),(16,34),(6,29)],'W');poly(c,[(13,25),(25,13),(37,25)],'R');c.rect(16,25,18,6,'T');line(c,[(51,23),(58,30),(72,16)],'G',4);c.outline();return c


def frame_predict(f,n):
    c=Canvas();t=f/n
    # A visible pattern is extended into the future using a dashed projection.
    c.rect(5,5,70,69,'W');line(c,[(12,13),(12,65),(69,65)],'D',2);line(c,[(18,55),(29,44),(40,49),(50,30)],'B',3);c.rect(49,10,2,54,'N')
    pts=[(50,30),(56,24),(62,18),(68,12)]
    for i in range(3):
        if t>.15+i*.18:line(c,[pts[i],(round((pts[i][0]+pts[i+1][0])/2),round((pts[i][1]+pts[i+1][1])/2))],'O',3)
    if t>.6:poly(c,[(60,12),(69,9),(68,19)],'O')
    c.outline();return c


def frame_expect(f,n):
    c=Canvas();t=f/n
    # A person waits at a window, anticipating the arrival of a delivery vehicle.
    c.rect(5,7,70,47,'T');c.rect(9,11,62,39,'C');c.rect(9,39,62,11,'N');c.rect(38,11,4,39,'W');c.rect(9,29,62,4,'W');c.rect(12,46,24,20,'S');c.rect(12,46,24,5,'H');c.rect(28,54,4,3,'K');c.rect(8,66,32,9,'P');x=55-round(10*min(1,t*1.5));c.rect(x,34,13,9,'B');c.rect(x+13,37,5,6,'B');c.rect(x+2,43,4,4,'D');c.rect(x+12,43,4,4,'D');c.rect(x+3,36,6,3,'W');c.outline();return c


def frame_suppose(f,n):
    c=Canvas();t=f/n
    # An unopened box has a tentative possible content, not a confirmed fact.
    poly(c,[(9,45),(26,36),(45,45),(45,64),(26,73),(9,64)],'T');poly(c,[(9,45),(26,36),(45,45),(26,54)],'Y');poly(c,[(26,54),(45,45),(45,64),(26,73)],'H');c.rect(25,42,4,17,'L');c.rect(48,37,5,5,'N');c.rect(53,29,6,6,'N');poly(c,[(37,9),(44,5),(66,5),(74,12),(74,27),(67,34),(44,34),(37,27)],'W');c.rect(44,13,12,15,'R');c.rect(47,15,6,3,'M');d=round(2*sin(t*2*pi));line(c,[(61,14+d),(65,10+d),(70,13+d),(70,18+d),(65,22+d)],'P',2);c.rect(64,26+d,3,3,'P');c.outline();return c


def frame_wonder(f,n):
    c=Canvas();t=f/n
    # A curious observer wonders what lies beyond a closed door.
    c.rect(42,9,30,61,'H');c.rect(46,13,22,53,'T');c.rect(49,17,16,19,'L');c.rect(60,40,4,5,'Y');c.rect(8,39,25,24,'E');c.rect(8,39,25,6,'h');c.rect(24,49,4,4,'K');c.rect(5,63,31,12,'G');line(c,[(27,69),(34,54),(29,49)],'E',5);d=round(3*sin(t*2*pi));line(c,[(13,15+d),(18,9+d),(26,9+d),(31,14+d),(31,20+d),(22,26+d)],'P',3);c.rect(20,30+d,5,4,'P');c.outline();return c


def frame_realise(f,n):
    c=Canvas();t=f/n
    # A puzzling arrangement suddenly makes sense when its missing connection is found.
    c.rect(8,43,29,23,'S');c.rect(8,43,29,6,'H');c.rect(14,53,4,3,'K');c.rect(26,53,4,3,'K');c.rect(5,66,35,9,'B');c.rect(44,37,29,32,'W');c.rect(47,40,10,10,'B');c.rect(61,56,10,10,'B');
    if t<.45:line(c,[(17,13),(22,8),(30,8),(35,13),(35,19),(26,26)],'P',3);c.rect(24,30,4,4,'P');line(c,[(15,61),(27,61)],'K',2)
    else:
        line(c,[(52,45),(65,61)],'G',3);poly(c,[(17,14),(21,7),(30,7),(35,14),(34,21),(29,27),(23,27),(18,21)],'Y');c.rect(23,27,6,6,'N');line(c,[(15,60),(22,63),(30,60)],'K',2)
    c.outline();return c


def frame_recognise(f,n):
    c=Canvas();t=f/n
    # A familiar face is matched with a previously seen photograph.
    c.rect(5,8,30,37,'N');c.rect(8,11,24,31,'W');c.rect(13,15,14,15,'E');c.rect(13,15,14,4,'h');c.rect(16,21,3,3,'K');c.rect(22,21,3,3,'K');poly(c,[(13,30),(27,30),(30,39),(10,39)],'G');c.rect(47,17,23,24,'E');c.rect(47,17,23,6,'h');c.rect(52,27,4,3,'K');c.rect(62,27,4,3,'K');line(c,[(52,35),(58,38),(65,35)],'K',1);c.rect(43,41,31,32,'G');d=round(4*sin(t*pi));line(c,[(35,24+d),(44,24+d)],'O',2)
    if t>.35:line(c,[(11,58),(19,66),(32,51)],'G',4)
    c.outline();return c


def frame_confuse(f,n):
    c=Canvas();t=f/n
    # Two distinct labels become crossed, leaving a person unsure which belongs where.
    c.rect(6,7,25,22,'W');c.rect(49,7,25,22,'W');c.rect(12,13,13,10,'R');poly(c,[(55,23),(61,12),(68,23)],'B');c.rect(9,34,19,10,'B');c.rect(52,34,19,10,'R');d=round(2*sin(t*2*pi));line(c,[(19,29),(61,35+d)],'R',2);line(c,[(61,29),(19,35-d)],'B',2);c.rect(27,48,26,21,'S');c.rect(27,48,26,5,'A');line(c,[(32,56),(37,53)],'H',2);line(c,[(43,53),(48,56)],'H',2);c.rect(33,58,4,3,'K');c.rect(44,58,4,3,'K');line(c,[(34,66),(46,64)],'K',1);c.rect(24,69,32,6,'P');c.outline();return c

ACTIONS_REASONING_REMAINING={
 'believe':(frame_believe,'A listener accepts a statement from another person about an unseen house.'),
 'predict':(frame_predict,'A visible data pattern is extended into the future as a dashed projection.'),
 'expect':(frame_expect,'A person waits at a window for an anticipated delivery vehicle.'),
 'suppose':(frame_suppose,'An unopened box has a tentative possible content accompanied by uncertainty.'),
 'wonder':(frame_wonder,'A curious observer wonders what is behind a closed door.'),
 'realise':(frame_realise,'A missing connection becomes clear, triggering a moment of understanding.'),
 'recognise':(frame_recognise,'A familiar face is matched with a previously seen photograph.'),
 'confuse':(frame_confuse,'Crossed associations between two objects and their labels produce uncertainty.'),
}
