"""Individual digital media and communication scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_message(f,n):
    c=Canvas();t=f/n
    c.rect(12,5,56,70,'D');c.rect(16,10,48,59,'C');c.rect(16,10,48,8,'B');c.rect(34,71,12,2,'N')
    poly(c,[(20,23),(52,23),(52,38),(29,38),(23,44),(23,38),(20,38)],'W');c.rect(25,27,22,2,'N');c.rect(25,32,15,2,'N')
    d=round(7*(1-min(1,t*1.6)));poly(c,[(30,46+d),(60,46+d),(60,59+d),(56,59+d),(56,64+d),(49,59+d),(30,59+d)],'G');c.rect(34,50+d,20,2,'W');c.rect(34,55+d,15,2,'W');c.outline();return c


def frame_audio(f,n):
    c=Canvas();t=f/n
    c.rect(5,14,70,53,'D');c.rect(9,18,62,45,'B');poly(c,[(13,33),(21,33),(30,25),(30,50),(21,43),(13,43)],'W')
    for i in range(13):
        x=34+i*2;h=2+round(10*abs(sin(i*.8+t*4*pi)));c.rect(x,38-h,1,2*h,'C')
    c.rect(15,55,50,3,'N');x=15+round(t*49);c.rect(15,55,max(1,x-15),3,'G');c.rect(x,53,3,7,'W');c.outline();return c


def frame_recording(f,n):
    c=Canvas();t=f/n
    poly(c,[(31,7),(49,7),(55,13),(55,37),(49,44),(31,44),(25,37),(25,13)],'D');c.rect(29,12,22,25,'N')
    for y in range(15,35,5):c.rect(31,y,18,2,'D')
    line(c,[(20,29),(20,40),(28,50),(52,50),(60,40),(60,29)],'D',4);c.rect(38,51,5,13,'D');c.rect(26,64,28,5,'D')
    col='R' if int(t*4)%2==0 else 'r';c.rect(62,8,11,11,col)
    for i,x in enumerate((7,13,66,72)):
        h=3+round(6*abs(sin(t*4*pi+i)));c.rect(x,35-h,3,2*h,'R')
    c.outline();return c


def frame_podcast(f,n):
    c=Canvas();t=f/n
    # A presenter speaks into a studio microphone while an audio episode plays.
    c.rect(5,5,70,69,'L');c.rect(12,10,30,30,'E');c.rect(12,10,30,8,'h');c.rect(18,24,5,5,'K');c.rect(33,24,5,5,'K');d=round(2*abs(sin(t*4*pi)));c.rect(24,33,10,3+d,'K');c.rect(10,40,34,21,'P')
    line(c,[(10,24),(10,13),(17,6),(37,6),(44,13),(44,24)],'D',3);c.rect(7,22,7,13,'B');c.rect(41,22,7,13,'B')
    c.rect(52,26,12,20,'D');c.rect(54,29,8,3,'N');c.rect(54,35,8,3,'N');line(c,[(48,37),(48,46),(53,51),(63,51),(68,46),(68,37)],'D',2);line(c,[(58,51),(58,61)],'D',3)
    c.rect(5,62,70,12,'B');poly(c,[(10,64),(10,72),(18,68)],'W')
    for i in range(12):h=1+round(4*abs(sin(t*4*pi+i)));c.rect(24+i*4,68-h,2,2*h,'C')
    c.outline();return c


def frame_app(f,n):
    c=Canvas();t=f/n
    c.rect(15,5,50,70,'D');c.rect(19,10,42,59,'C');c.rect(33,71,14,2,'N')
    for row in range(3):
        for col in range(3):x=23+col*12;y=16+row*13;c.rect(x,y,10,10,('B','G','P','R','Y','O')[(row*3+col)%6]);c.rect(x+3,y+3,4,4,'W')
    if t>.35:
        d=round(12*sin((t-.35)/.65*pi));c.rect(34-d,29-d,12+2*d,12+2*d,'Y');poly(c,[(40,31-d),(46+d,40),(40,47+d),(34-d,40)],'W')
    c.outline();return c


def frame_blog(f,n):
    c=Canvas();t=f/n
    c.rect(6,5,68,70,'D');c.rect(9,8,62,64,'W');c.rect(9,8,62,8,'P');c.rect(13,20,33,5,'B');c.rect(13,29,23,20,'C');poly(c,[(14,47),(24,33),(35,47)],'G');c.rect(28,31,5,5,'Y')
    for i,w in enumerate((27,23,25,20)):c.rect(40,29+i*5,w,2,'N')
    c.rect(13,54,54,2,'N');c.rect(13,59,25,4,'B');c.rect(13,66,45,2,'N');d=round(2*sin(t*2*pi));c.rect(59,59+d,7,3,'G');c.outline();return c


def frame_post(f,n):
    c=Canvas();t=f/n
    # A published social post contains an author, image, caption and reaction.
    c.rect(9,6,62,68,'N');c.rect(12,9,56,62,'W');c.rect(16,13,10,10,'S');c.rect(16,13,10,3,'H');c.rect(30,14,24,3,'D');c.rect(30,19,14,2,'N')
    c.rect(16,27,48,24,'C');c.rect(16,43,48,8,'B');poly(c,[(16,43),(29,30),(42,43)],'G');c.rect(54,30,6,6,'Y');c.rect(16,55,44,2,'N')
    d=round(2*sin(t*pi));x=23;y=64;poly(c,[(x,y-3-d),(x-4-d,y-6-d),(x-8-d,y-3-d),(x-7-d,y+1),(x,y+6+d),(x+7+d,y+1),(x+8+d,y-3-d),(x+4+d,y-6-d)],'R');c.rect(40,61,17,5,'N');c.outline();return c


def frame_picture(f,n):
    c=Canvas();t=f/n
    c.rect(7,9,66,60,'N');c.rect(10,12,60,54,'W');c.rect(15,17,50,44,'C');c.rect(15,44,50,17,'B');poly(c,[(15,44),(30,24),(46,44)],'P');poly(c,[(34,44),(50,30),(65,44)],'G');c.rect(53,21,8,8,'Y')
    d=round(2*sin(t*2*pi));line(c,[(20+d,49),(35+d,49)],'W',1);line(c,[(40-d,55),(55-d,55)],'C',2);c.outline();return c

DIGITAL_MEDIA={
 'message':(frame_message,'A digital conversation displays an incoming message and a newly appearing reply.'),
 'audio':(frame_audio,'A speaker symbol and animated waveform represent playable audio.'),
 'recording':(frame_recording,'A microphone captures sound while a red recording indicator flashes.'),
 'podcast':(frame_podcast,'A studio presenter speaks into a microphone above an audio episode player.'),
 'app':(frame_app,'A touchscreen application opens from its icon on a phone.'),
 'blog':(frame_blog,'A blog page displays article headings, illustrations and written entries.'),
 'post':(frame_post,'A social-media publication displays its author, picture, caption and reaction.'),
 'picture':(frame_picture,'A rectangular picture presents an illustrated mountain and lake landscape.'),
}
