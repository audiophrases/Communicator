"""Head, face and hair, with distinct framing and anatomical emphasis."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_head(f,n):
    t=f/n;c=Canvas()
    # Side profile includes the skull, jaw, ear and upper neck.
    poly(c,[(23,7),(43,7),(56,13),(63,26),(62,36),(71,43),(63,47),(63,56),(54,63),(47,64),(47,74),(29,74),(29,59),(19,49),(15,29),(17,16)],'S')
    poly(c,[(17,16),(23,7),(43,7),(56,13),(62,24),(49,20),(39,25),(29,38),(19,39),(15,29)],'H')
    poly(c,[(26,37),(34,35),(38,41),(35,50),(28,50),(24,44)],'E')
    line(c,[(29,40),(33,39),(34,45)],'e',2)
    c.rect(53,30,4,4,'K');c.rect(58,52,5,2,'T')
    c.rect(30,68,16,6,'E')
    if .25<t<.7:
        line(c,[(7,16),(4,29),(7,44),(12,53)],'Y',3)
    c.outline();return c


def frame_face(f,n):
    t=f/n;c=Canvas()
    # Frontal close-up emphasises facial features rather than the skull or neck.
    poly(c,[(19,8),(61,8),(70,20),(70,51),(61,65),(49,73),(31,73),(19,65),(10,51),(10,20)],'S')
    poly(c,[(10,20),(16,8),(31,3),(50,3),(64,8),(70,20),(60,16),(43,19),(25,16),(18,24),(10,24)],'H')
    c.rect(5,32,8,16,'S');c.rect(67,32,8,16,'S')
    for x in (23,48):
        c.rect(x,26,10,3,'H')
        if .44<t<.55:c.rect(x,34,10,2,'K')
        else:
            c.rect(x,31,10,9,'W');c.rect(x+3,32,5,7,'K')
    poly(c,[(39,34),(35,47),(44,47),(42,34)],'E')
    c.rect(16,44,8,4,'M');c.rect(56,44,8,4,'M')
    line(c,[(28,56),(34,60),(46,60),(52,56)],'K',2)
    c.outline();return c


def frame_hair(f,n):
    t=f/n;c=Canvas()
    # Hair occupies most of the silhouette; loose ends move gently.
    d=round(3*sin(t*2*pi))
    poly(c,[(17,11),(30,5),(48,5),(62,11),(71,26),(70,53),(73-d,69),(59,73),(51,63),(28,63),(20,73),(7+d,69),(10,53),(9,26)],'A')
    poly(c,[(22,13),(34,9),(47,9),(59,14),(65,25),(61,30),(51,20),(40,22),(30,17),(19,34),(15,29)],'T')
    poly(c,[(25,27),(35,21),(48,24),(56,34),(56,49),(49,58),(40,62),(31,58),(24,49)],'S')
    c.rect(30,36,4,4,'K');c.rect(46,36,4,4,'K')
    line(c,[(35,50),(40,53),(45,50)],'K',2)
    for x in (12,19,62,68):
        shift=d if x<40 else -d
        line(c,[(x,39),(x-2,52),(x+shift,66)],'a',3)
    c.outline();return c


NOUNS_HEAD={
 'head':(frame_head,'A side-profile head shows the skull, jaw, ear and upper neck.'),
 'face':(frame_face,'A frontal face prominently displays both eyes, nose, cheeks and mouth, with a brief blink.'),
 'hair':(frame_hair,'Long auburn hair frames a smaller face, with gently moving strands.'),
}
