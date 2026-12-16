"""Commercial actions distinguished by buyer, seller and payment focus."""
from generate_pixel_direct import Canvas,draw_person
from pixel_core_actions import poly,line
from pixel_core_movement import progress


def coin(c,x,y):
    poly(c,[(x-4,y-6),(x+4,y-6),(x+6,y-4),(x+6,y+4),(x+4,y+6),(x-4,y+6),(x-6,y+4),(x-6,y-4)],'Y')
    c.rect(x-1,y-4,2,8,'O');c.rect(x-4,y-1,8,2,'O')


def apple(c,x,y):
    poly(c,[(x-7,y-4),(x-3,y-7),(x,y-5),(x+4,y-7),(x+8,y-3),(x+7,y+5),(x+3,y+8),(x-4,y+8),(x-8,y+3)],'R')
    c.rect(x-1,y-11,3,6,'T');c.rect(x+2,y-10,6,3,'G');c.rect(x-5,y-3,3,3,'W')


def transaction(f,n,selling):
    t=f/n;c=Canvas()
    draw_person(c,17,26,shirt='P',shirt_sh='p',hair='H',expr='happy')
    draw_person(c,63,26,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    # Shop counter and merchandise shelf remain stable.
    c.rect(43,54,34,8,'T');c.rect(47,62,26,13,'t')
    c.rect(55,6,21,6,'T');apple(c,62,17)
    p=progress(t,.1,.48);q=progress(t,.52,.9)
    x=round(24+30*p);y=round(53-10*p*(1-p))
    ax=round(54-30*q);ay=round(37-9*q*(1-q))
    if t<.5:
        line(c,[(24,43),(28,48),(x,y)],'E',5)
    else:
        line(c,[(56,43),(50,40),(ax,ay)],'S',5)
    coin(c,x,y);apple(c,ax,ay)
    # The orange focus arrow identifies whose perspective is represented.
    fx=63 if selling else 17
    poly(c,[(fx-3,3),(fx+3,3),(fx+3,13),(fx+8,13),(fx,21),(fx-8,13),(fx-3,13)],'O')
    c.outline();return c


def frame_buy(f,n):
    t=f/n;c=Canvas()
    # Customer receives purchased groceries in a shopping basket.
    draw_person(c,17,28,shirt='P',shirt_sh='p',hair='H',expr='happy')
    c.rect(43,55,33,7,'T');c.rect(47,62,25,12,'t')
    p=progress(t,.08,.42);q=progress(t,.48,.86)
    x=round(27+30*p)
    coin(c,x,48)
    if t<.45:line(c,[(24,45),(27,48),(x,48)],'E',5)
    ax=round(61-31*q);ay=round(23+34*q)
    apple(c,ax,ay)
    # Basket belongs to the customer and receives the apple after payment.
    line(c,[(22,55),(22,49),(39,49),(39,55)],'K',2)
    poly(c,[(19,55),(42,55),(38,72),(23,72)],'B')
    for xx in (25,31,37):c.rect(xx,58,2,10,'C')
    c.rect(19,54,24,4,'b')
    if t>.86:line(c,[(47,15),(53,21),(66,8)],'G',4)
    c.outline();return c


def frame_sell(f,n):
    t=f/n;c=Canvas()
    # Seller operates a till and receives money from a customer.
    draw_person(c,59,19,shirt='G',shirt_sh='g',hair='A',girl=True,expr='happy')
    c.rect(29,53,47,7,'T');c.rect(34,60,37,15,'t')
    # Register with display and opening cash drawer.
    c.rect(46,45,24,8,'n');c.rect(50,35,17,11,'N');c.rect(53,37,11,5,'C')
    p=progress(t,.08,.66);x=round(12+43*p);y=round(37+11*p)
    if t<.55:line(c,[(2,48),(10,46),(x,40)],'E',5)
    coin(c,x,y)
    if t>.66:
        c.rect(45,53,25,8,'K');c.rect(48,55,19,4,'Y');c.rect(55,56,4,2,'O')
        line(c,[(57,31),(63,25),(69,31)],'G',2)
    # Goods leaving the seller's counter toward the buyer.
    q=progress(t,.2,.65);ax=round(30-15*q)
    apple(c,ax,16)
    poly(c,[(29,3),(29,7),(14,7),(14,10),(6,5),(14,0),(14,3)],'O')
    c.outline();return c


def frame_pay(f,n):
    t=f/n;c=Canvas()
    # Close-up of a hand presenting a bank card to a payment terminal.
    c.rect(46,25,29,43,'n');c.rect(49,29,23,15,'C');c.rect(50,48,21,16,'N')
    for yy in (50,55,60):
        for xx in (52,58,64):c.rect(xx,yy,4,3,'W')
    p=progress(t,.08,.6);x=round(4+24*p)
    poly(c,[(0,51),(x+4,43),(x+18,43),(x+23,50),(x+18,60),(0,70)],'S')
    c.rect(x,26,27,17,'B');c.rect(x+3,30,7,5,'Y');c.rect(x+3,38,19,2,'C')
    if t>.65:
        line(c,[(53,36),(58,40),(67,32)],'G',3)
        for yy in (12,17,22):line(c,[(49,yy),(56,yy-3),(63,yy)],'G',2)
    c.outline();return c


ACTION_COMMERCE={
 'buy':(frame_buy,'A customer pays and receives groceries in their shopping basket.'),
 'sell':(frame_sell,'A shopkeeper supplies merchandise and receives money in a cash register.'),
 'pay':(frame_pay,'A hand presents a bank card to a payment terminal, which confirms the payment.'),
}
