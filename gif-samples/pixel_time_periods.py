"""Individual longer time periods, historical concepts and calendar celebrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_decade(f,n):
    c=Canvas();t=f/n
    # Ten annual calendar pages arranged in two rows, progressively counted.
    for i in range(10):
        x=6+(i%5)*14;y=13+(i//5)*26;c.rect(x,y,12,22,'W');c.rect(x,y,12,6,'B' if i<=int(t*10) else 'N');digit(c,x+2,y+10,(i+1)//10,'D',1);digit(c,x+7,y+10,(i+1)%10,'D',1)
    line(c,[(6,63),(6,68),(74,68),(74,63)],'O',2);digit(c,32,63,1,'D',2);digit(c,41,63,0,'D',2);c.outline();return c


def frame_century(f,n):
    c=Canvas();t=f/n
    # Ten rows of ten year markers represent one hundred years.
    c.rect(5,5,70,70,'W');c.rect(5,5,70,16,'P');digit(c,26,8,1,'W',2);digit(c,35,8,0,'W',2);digit(c,44,8,0,'W',2);k=int(t*100)
    for i in range(100):
        x=10+i%10*6;y=24+i//10*5;c.rect(x,y,4,4,'B' if i<=k else 'N')
    c.outline();return c


def frame_season(f,n):
    c=Canvas();t=f/n
    # One tree cycles through blossom, green leaves, autumn foliage and bare winter branches.
    s=min(3,int(t*4));c.rect(5,5,70,69,('C','C','L','N')[s]);c.rect(5,66,70,8,('G','g','T','W')[s]);c.rect(36,34,8,34,'H');line(c,[(40,48),(22,28),(15,19)],'H',5);line(c,[(40,43),(58,24),(66,16)],'H',5);line(c,[(40,35),(40,13)],'H',4)
    if s<3:
        col=('M','G','O')[s]
        for x,y in ((16,19),(25,28),(39,13),(52,24),(65,17),(39,31),(23,38),(58,38)):
            poly(c,[(x+round(10*cos(a*pi/12)),y+round(9*sin(a*pi/12))) for a in range(24)],col)
            if s==0:c.rect(x-2,y-2,4,4,'W')
    else:
        for x,y in ((12,13),(29,21),(56,12),(69,35),(18,48)):c.rect(x,y+round(3*sin(t*8*pi)),3,3,'W')
    for i in range(4):c.rect(25+i*8,70,6,3,'Y' if i==s else 'D')
    c.outline();return c


def frame_ancient(f,n):
    c=Canvas();t=f/n
    # A weathered ancient stone temple stands amid sand and broken columns.
    c.rect(5,5,70,69,'L');c.rect(5,59,70,15,'T');poly(c,[(10,26),(40,9),(70,26)],'T');c.rect(10,26,60,6,'H');c.rect(13,32,54,4,'Y');
    for x in (16,30,44):c.rect(x,36,8,23,'T');c.rect(x+2,38,2,19,'L');c.rect(x-2,36,12,3,'H')
    c.rect(58,46,8,13,'T');poly(c,[(58,46),(61,42),(66,46)],'H');c.rect(10,59,60,4,'H');c.rect(6,63,68,4,'T');line(c,[(35,19),(39,23),(35,27)],'H',1);d=round(4*sin(t*2*pi));c.rect(10+d,70,12,2,'Y');c.outline();return c


def frame_historical(f,n):
    c=Canvas();t=f/n
    # An open historical record shows an old sailing vessel and a period building.
    poly(c,[(6,17),(35,12),(40,17),(45,12),(74,17),(74,69),(45,64),(40,69),(35,64),(6,69)],'T');poly(c,[(8,19),(35,15),(40,20),(40,65),(35,61),(8,65)],'L');poly(c,[(40,20),(45,15),(72,19),(72,65),(45,61),(40,65)],'W');poly(c,[(13,43),(34,43),(30,49),(18,49)],'H');line(c,[(24,43),(24,25)],'H',2);poly(c,[(24,26),(14,39),(24,39)],'W');poly(c,[(26,29),(35,40),(26,40)],'N');c.rect(49,34,19,17,'T');poly(c,[(46,34),(58,24),(71,34)],'H');c.rect(56,42,5,9,'D');c.rect(51,36,4,5,'B');c.rect(63,36,4,5,'B');d=round(3*sin(t*2*pi));c.rect(14+d,55,18,2,'H');c.rect(48,55,20,2,'H');c.outline();return c


def frame_historic(f,n):
    c=Canvas();t=f/n
    # A notable event is commemorated by a highlighted newspaper front-page photograph.
    c.rect(9,6,62,68,'W');c.rect(14,11,52,9,'D');c.rect(14,24,52,4,'N');c.rect(14,32,52,26,'C');c.rect(14,49,52,9,'G');line(c,[(37,54),(37,34)],'D',2);poly(c,[(38,34),(56,36),(38,44)],'R');
    for x,col in ((19,'B'),(28,'P'),(48,'G'),(58,'B')):c.rect(x,44,5,5,'S');c.rect(x-1,49,7,8,col)
    for y in (62,67):c.rect(14,y,37,2,'N')
    d=round(2*sin(t*2*pi));pts=[]
    for i in range(10):
        a=-pi/2+i*pi/5;r=9+d if i%2==0 else 4;pts.append((61+round(r*cos(a)),63+round(r*sin(a))))
    poly(c,pts,'Y');c.outline();return c


def frame_christmas(f,n):
    c=Canvas();t=f/n
    # A decorated Christmas tree stands beside wrapped gifts on December 25.
    c.rect(5,5,70,69,'D');c.rect(48,8,24,23,'W');c.rect(48,8,24,6,'R');digit(c,52,17,2,'D',2);digit(c,61,17,5,'D',2);c.rect(27,58,8,12,'H');poly(c,[(31,10),(17,31),(45,31)],'G');poly(c,[(31,22),(11,45),(51,45)],'g');poly(c,[(31,34),(6,62),(56,62)],'G');poly(c,[(31,6),(34,12),(41,12),(36,17),(38,23),(31,19),(24,23),(26,17),(21,12),(28,12)],'Y')
    for i,(x,y) in enumerate(((24,29),(38,36),(19,46),(32,49),(44,53),(15,57))):c.rect(x-2,y-2,5,5,'Y' if (i+int(t*6))%3==0 else 'R')
    c.rect(7,63,14,10,'P');c.rect(12,63,4,10,'Y');c.rect(49,58,23,15,'R');c.rect(58,58,4,15,'W');c.rect(49,63,23,3,'W');c.outline();return c


def frame_new_year(f,n):
    c=Canvas();t=f/n
    # January 1 is explicitly marked beneath a celebratory midnight fireworks display.
    c.rect(5,5,70,69,'D');c.rect(23,42,34,31,'W');c.rect(23,42,34,8,'R');digit(c,28,55,0,'D',2);digit(c,37,55,1,'D',2);c.rect(46,53,2,14,'N');digit(c,50,56,1,'B',1)
    for j,(x,y,col) in enumerate(((19,20,'Y'),(51,17,'M'),(64,34,'C'))):
        u=(t+j*.31)%1;r=3+round(u*11)
        for i in range(8):a=i*pi/4;xx=x+round(r*cos(a));yy=y+round(r*sin(a));c.rect(xx,yy,2,2,col)
    c.outline();return c

TIME_PERIODS={
 'decade':(frame_decade,'Ten annual calendar cards are counted in sequence.'),
 'century':(frame_century,'A grid of one hundred year markers fills progressively beneath the number 100.'),
 'season':(frame_season,'A tree changes through four representative temperate-climate seasons.'),
 'ancient':(frame_ancient,'A weathered ancient stone temple stands among damaged columns.'),
 'historical':(frame_historical,'An old illustrated record depicts past architecture and transport.'),
 'historic':(frame_historic,'A commemorative star highlights a newspaper photograph of a notable event.'),
 'christmas':(frame_christmas,'A December 25 calendar date accompanies a decorated Christmas tree and gifts.'),
 "new year's day":(frame_new_year,'January 1 is represented by a calendar date beneath celebratory fireworks.'),
}
