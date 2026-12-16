"""Individually authored grammatical concepts. These contextual illustrations require careful semantic review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_am(f,n):
    c=Canvas();t=f/n
    # First-person identity: the speaker indicates themself beside their own portrait.
    c.rect(8,17,30,30,'S');c.rect(8,17,30,7,'A');c.rect(14,29,5,4,'K');c.rect(27,29,5,4,'K');line(c,[(15,40),(23,43),(31,40)],'K',2);poly(c,[(10,47),(36,47),(44,58),(44,74),(4,74),(4,58)],'B');d=round(3*sin(t*2*pi));line(c,[(38,64),(31,59),(23,52+d)],'S',6);c.rect(49,12,25,38,'N');c.rect(52,15,19,32,'W');c.rect(55,20,13,13,'S');c.rect(55,20,13,4,'A');c.rect(57,26,3,2,'K');c.rect(63,26,3,2,'K');c.rect(54,33,15,10,'B');c.rect(51,57,20,3,'G');c.rect(51,64,20,3,'G');c.outline();return c


def frame_are(f,n):
    c=Canvas();t=f/n
    # Plural identity: three people are members of the same team.
    for i,(x,skin,hair) in enumerate(((15,'S','H'),(40,'E','h'),(65,'S','A'))):
        c.rect(x-9,24,18,22,skin);c.rect(x-9,24,18,5,hair);c.rect(x-6,33,3,3,'K');c.rect(x+3,33,3,3,'K');line(c,[(x-4,41),(x,43),(x+4,41)],'K',1);c.rect(x-11,46,22,27,'G');c.rect(x-4,51,8,7,'Y')
    d=round(2*sin(t*2*pi));line(c,[(6,20+d),(6,11+d),(74,11+d),(74,20+d)],'O',2);c.rect(33,5,14,7,'Y');c.outline();return c


def frame_is(f,n):
    c=Canvas();t=f/n
    # A single subject has a present state: a person is happy.
    c.rect(16,12,48,42,'E');c.rect(16,12,48,10,'h');c.rect(25,30,7,5,'K');c.rect(48,30,7,5,'K');line(c,[(28,43),(40,49),(52,43)],'K',3);poly(c,[(20,54),(60,54),(72,65),(72,75),(8,75),(8,65)],'P');d=round(2*sin(t*2*pi));line(c,[(5,24+d),(10,24+d)],'Y',2);line(c,[(7,21+d),(7,27+d)],'Y',2);line(c,[(69,15-d),(75,15-d)],'Y',2);line(c,[(72,12-d),(72,18-d)],'Y',2);c.outline();return c


def frame_was(f,n):
    c=Canvas();t=f/n
    # A single person's former state is shown in a past photograph.
    c.rect(7,6,36,49,'N');c.rect(10,9,30,43,'L');c.rect(15,14,20,21,'S');c.rect(15,14,20,5,'H');c.rect(19,23,3,3,'K');c.rect(28,23,3,3,'K');c.rect(13,35,24,13,'B');c.rect(52,35,18,20,'S');c.rect(52,35,18,5,'H');c.rect(56,44,3,3,'K');c.rect(64,44,3,3,'K');c.rect(49,55,24,19,'G');c.rect(5,64,36,8,'N');d=round(8*sin(t*pi));line(c,[(56-d,20),(26,20)],'O',2);poly(c,[(30,15),(21,20),(30,25)],'O');c.outline();return c


def frame_were(f,n):
    c=Canvas();t=f/n
    # A group was together in an earlier photograph, contrasted with a later empty place.
    c.rect(5,7,70,43,'N');c.rect(8,10,64,37,'L');
    for x,skin,shirt in ((18,'E','B'),(40,'S','G'),(62,'S','P')):
        c.rect(x-7,16,14,14,skin);c.rect(x-7,16,14,4,'H');c.rect(x-4,22,3,3,'K');c.rect(x+2,22,3,3,'K');c.rect(x-9,30,18,14,shirt)
    c.rect(46,57,27,6,'T');c.rect(49,63,4,10,'H');c.rect(66,63,4,10,'H');d=round(4*sin(t*2*pi));line(c,[(39,66),(16+d,66),(16+d,51)],'O',2);poly(c,[(11+d,55),(16+d,46),(21+d,55)],'O');c.outline();return c


def frame_did(f,n):
    c=Canvas();t=f/n
    # A completed past action leaves a visible finished result.
    c.rect(5,8,43,59,'W');c.rect(10,13,32,5,'N');c.rect(10,25,10,10,'N');c.rect(10,41,10,10,'N');c.rect(25,28,17,3,'D');c.rect(25,44,17,3,'D');line(c,[(11,29),(15,33),(21,24)],'G',2);line(c,[(11,45),(15,49),(21,40)],'G',2);c.rect(54,23,19,20,'E');c.rect(54,23,19,5,'h');c.rect(58,31,3,3,'K');c.rect(66,31,3,3,'K');c.rect(51,43,25,30,'P');d=round(3*sin(t*pi));line(c,[(52,55),(44,57),(36,53+d)],'E',5);line(c,[(51,12),(37,12)],'O',3);poly(c,[(40,7),(30,12),(40,17)],'O');c.outline();return c


def frame_had(f,n):
    c=Canvas();t=f/n
    # A formerly possessed bicycle is shown in a dated photograph; the current rack is empty.
    c.rect(5,7,70,42,'N');c.rect(8,10,64,36,'L');
    for x in (23,57):line(c,[(x+round(10*cos(a*pi/16)),34+round(10*sin(a*pi/16))) for a in range(33)],'D',2)
    line(c,[(23,34),(33,16),(43,34),(23,34),(40,21),(57,34),(49,15),(56,12)],'R',2);c.rect(29,15,10,3,'D');line(c,[(46,72),(46,58),(68,58),(68,72)],'N',4);d=round(3*sin(t*2*pi));line(c,[(36,66),(18+d,66),(18+d,51)],'O',2);poly(c,[(13+d,55),(18+d,47),(23+d,55)],'O');c.outline();return c


def frame_used_to(f,n):
    c=Canvas();t=f/n
    # A repeated former habit is contrasted with a different present activity.
    for i,x in enumerate((5,29,53)):
        c.rect(x,5,21,31,'N');c.rect(x+2,7,17,27,'W');c.rect(x+3,8,15,5,'B');
        for xx in (x+6,x+15):line(c,[(xx+round(4*cos(a*pi/8)),26+round(4*sin(a*pi/8))) for a in range(17)],'D',1)
        line(c,[(x+6,26),(x+10,18),(x+15,26),(x+6,26)],'R',1)
    c.rect(7,43,66,30,'L');c.rect(29,47,18,14,'S');c.rect(29,47,18,4,'A');c.rect(26,61,24,11,'G');d=round(2*sin(t*2*pi));poly(c,[(16,57+d),(38,61+d),(60,57+d),(60,69+d),(38,73+d),(16,69+d)],'W');line(c,[(38,61+d),(38,73+d)],'N',1);c.outline();return c


def frame_will(f,n):
    c=Canvas();t=f/n
    # A planned future journey is indicated on a later calendar date.
    c.rect(7,7,66,65,'N');c.rect(10,10,60,59,'W');c.rect(10,10,60,9,'B');
    for i in range(4):
        for j in range(3):c.rect(14+i*14,24+j*12,10,8,'N')
    c.rect(14,24,10,8,'G');c.rect(56,48,10,8,'Y');u=min(1,t*1.5);x=19+round(42*u);y=28+round(24*u);line(c,[(19,28),(x,y)],'O',3);poly(c,[(x-7,y-7),(x+3,y+1),(x-7,y+6)],'O');c.outline();return c


def frame_would(f,n):
    c=Canvas();t=f/n
    # A hypothetical situation shows a possible action if its condition were met.
    c.rect(5,8,30,30,'W');c.rect(10,14,21,18,'C');poly(c,[(12,29),(15,18),(23,18),(29,29)],'G');c.rect(45,8,30,30,'W');poly(c,[(49,30),(59,12),(71,30)],'N');poly(c,[(55,19),(59,12),(64,19)],'W');c.rect(8,51,20,19,'E');c.rect(8,51,20,5,'h');c.rect(5,70,26,5,'B');c.rect(26,43,6,6,'N');c.rect(32,38,7,6,'N');d=round(3*sin(t*2*pi));line(c,[(35,23),(44+d,23)],'O',2);poly(c,[(41+d,18),(49+d,23),(41+d,28)],'O');line(c,[(51,51),(56,46),(64,46),(69,51),(69,57),(61,63)],'P',3);c.rect(59,67,4,4,'P');c.outline();return c

ACTIONS_GRAMMAR_FINAL={
 'am':(frame_am,'First-person identity illustrated by a speaker indicating their own portrait.'),
 'are':(frame_are,'Plural identity illustrated by a group sharing a team affiliation.'),
 'is':(frame_is,'Third-person singular present state illustrated by one happy person.'),
 'was':(frame_was,'A past photograph illustrates a former state of one person.'),
 'were':(frame_were,'A group photograph illustrates a former shared presence.'),
 'did':(frame_did,'A completed checklist represents an action performed in the past.'),
 'had':(frame_had,'A photograph of a formerly owned bicycle contrasts with a current empty rack.'),
 'used to':(frame_used_to,'Repeated bicycle journeys in earlier calendar panels contrast with a different present activity.'),
 'will':(frame_will,'A marked later calendar date illustrates a future event.'),
 'would':(frame_would,'A hypothetical condition and a possible consequent action illustrate the conditional.'),
}
