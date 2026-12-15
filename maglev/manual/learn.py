"""Run from maglev/manual after art.py. Each spread has a question, a picture and something to do."""
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from pathlib import Path
from math import cos,sin,pi,atan2
for f,n in [('trebucbd','B'),('trebuc','R')]:pm.registerFont(TTFont(n,'C:/Windows/Fonts/'+f+'.ttf'))
out=Path('../../robot-sim/public/oliver')
navy='#102c47';blue='#115da4';sea='#007363';red='#b53c20';gold='#ffd260';ice='#edf5fc';mint='#e2f6ef';snow='#ffffff';grey='#bacfe1'
def box(x,y,w,h,col=ice,r=9):
 c.setFillColor(HexColor(col));c.roundRect(x,y,w,h,r,stroke=0,fill=1)
def dot(x,y,r,col):
 c.setFillColor(HexColor(col));c.circle(x,y,r,fill=1,stroke=0)
def line(x,y,a,b,col=navy,w=2):
 c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.line(x,y,a,b)
def arrow(x,y,a,b,col=blue):
 line(x,y,a,b,col,4)
 t=atan2(b-y,a-x)
 for f in [-.52,.52]:line(a,b,a-12*cos(t+f),b-12*sin(t+f),col,4)
def txt(x,y,t,size=16,col=navy,font='B',width=730):
 size=min(size,width*size/max(1,pm.stringWidth(t,font,size)))
 c.setFont(font,size);c.setFillColor(HexColor(col));c.drawString(x,y,t)
def para(x,y,t,w=316,size=18,col=navy,font='R'):
 for s in simpleSplit(t,font,size,w):
  txt(x,y,s,size,col,font,w);y-=size*1.25
 return y
def begin(file,title):
 global c,book
 c=canvas.Canvas(str(out/(file+'.pdf')),pagesize=(792,612));book=title;c.setTitle(title)
def page(title,section):
 n=c.getPageNumber();key=str(n);c.bookmarkPage(key);c.addOutlineEntry(title,key)
 box(0,558,792,54,navy,0);txt(32,578,book.upper(),15,snow);txt(478,578,section.upper(),14,gold,width=273)
 txt(32,504,title,32,width=720)
 line(32,38,760,38,grey,1);txt(33,17,'OLIVER EXPRESS     /     ENGINEERING LAB                                    THREE MAGNET LANES     •     R3',11,blue)
 txt(731,16,'%02d'%n,14)
def photo(name):
 box(32,162,386,305,snow)
 c.drawImage(name,32,173,386,280,preserveAspectRatio=True,anchor='c')
def end(label,t):
 box(32,54,728,87,mint)
 txt(47,110,label,14,sea)
 assert para(47,86,t,696,16)>39,(c.getPageNumber(),t)
 c.showPage()
def lesson(title,tag,art,a,b,action,label='YOUR TURN'):
 page(title,tag);box(32,162,386,305)
 if isinstance(art,str):photo(art)
 else:art()
 y=para(438,442,a,316,18,blue,'B')
 y=para(438,y-14,b)
 if y<142:print('CHECK',book,c.getPageNumber(),y)
 end(label,action)
def car(x=102,y=290,w=242):
 box(x,y,w,53,blue,18)
 for i in range(4):box(x+19+i*(w-32)/4,y+25,(w-52)/4,17,ice,5)
 box(x+9,y+6,w-18,7,gold,3)
def corners():
 box(70,255,311,120,blue,27)
 for x,y,s in [(91,352,'A'),(360,352,'B'),(91,278,'C'),(360,278,'D')]:
  dot(x,y,15,gold);txt(x-6,y-6,s,17)
 box(137,272,178,86,ice)
 txt(161,308,'TOP VIEW',23)
 txt(69,405,'Far side',16,blue);txt(69,213,'Platform side',16,blue)
def polarity():
 for j,x in enumerate([63,178,293]):
  s='ABA'[j];co=sea if j==1 else blue
  for y in (238,337):
   box(x,y,92,45,co);txt(x+37,y+14,s,22,snow)
  arrow(x+46,312,x+46,333,sea);arrow(x+46,305,x+46,286,red)
 txt(79,414,'TRAIN   /   bottom faces',18);txt(79,193,'TRACK   /   top faces',18)
def rail():
 box(62,228,326,175,grey)
 for y,col in [(251,blue),(306,sea),(361,blue)]:box(65,y,320,17,col,3)
 line(225,230,225,400,navy,2)
 for x in (49,389):box(x,210,12,210,red,2)
 txt(88,431,'150 mm');txt(267,431,'150 mm');txt(98,184,'300 mm   /   two beams',18)
def balance():
 car(118,335,210);box(99,307,248,15,navy)
 box(120,208,206,99,blue);box(145,232,156,54,snow);txt(171,246,'208 g',30)
 txt(109,425,'Example scale reading',18,blue)
def gauge():
 box(70,335,305,55,blue);box(70,226,305,61,navy)
 box(41,296,190,31,gold,2);arrow(116,311,204,311)
 txt(92,354,'Underside of shoe',18,snow);txt(93,249,'Top of beam',18,snow)
 line(323,289,323,333,sea);line(314,289,332,289,sea);line(314,333,332,333,sea)
 txt(256,306,'gap',16,sea);txt(77,195,'Slide in gently. Never pry.',17)
def running():
 car(140,302,172);box(55,277,340,13,navy)
 for x in (57,387):box(x,265,12,112,red)
 arrow(150,401,298,401,sea);arrow(298,242,150,242,blue)
 txt(103,191,'There and back = 1 trip',19)
def wheel():
 box(79,241,291,146,blue,5)
 for x in (119,330):
  for y in (218,410):
   dot(x,y,22,sea);dot(x,y,7,snow)
 txt(137,307,'TRACK',27,snow)
 arrow(195,411,258,411);txt(150,178,'View from above',16)
begin('Bench-Test','Oliver’s bench test')
lesson('Can we make a train float?','01    /    Start here','../boarding.png',
'A bench test is a small tryout on a worktable before a big build.',
'Can four riders and two baskets float without scraping? You test. A grown-up helps.',
'Circle your guess.     Float     /     Touch     /     Unsure       My name __________________','MAKE A GUESS   /   It is OK to change your mind.')
lesson('What belongs on our test table?','02    /    Collect the kit','art/cargo.png',
'Build pages 7–13 and 29 first. Count 4 riders, 2 baskets and 2 beams. Find a pencil.',
'Adult brings the car, board, ruler, paper, scale and calipers to measure thin gaps.',
'Adult handles magnets, screws, small parts, cutting, drilling and clamps. Keep scraps locked away. Suspected swallowed magnet? Seek medical help immediately.','GROWN-UP CHECK   /   Work together throughout.')
lesson('Why make a short track?','03    /    Adult setup',rail,
'150 mm + 150 mm = 300 mm. Two beams make one join.',
'Adult uses build pages 17–20. Fix the middle beams with 4 screws. Holes face away from the platform. Align the join.',
'Use a level surface. Have two clamps and two flat wood stops at least 100 mm wide and 45 mm high ready. Check wheel fit on bare track before adding magnets.','ADULT   /   Reuse the long board and the middle four T marks.')
lesson('How heavy is our train?','04    /    Measure',balance,
'g means grams. A scale measures mass.',
'Weigh the car with doors and roof. Add all riders and baskets. Weigh again. The picture is an example.',
'Empty ______ g     With everybody ______ g     How many grams did you add? ______ g','WRITE YOUR OWN NUMBERS   /   Use a scale that reads to 1 g.')
lesson('Can you read the magnet code?','05    /    Adult setup',polarity,
'Read across. A, B, A. Same letters face each other.',
'Adult feeds three 296 mm strips into the fixed beams. Leave 2 mm at each end.',
'Clamp a stop flush across one end to cover every tunnel. Adult slides the car on, hooks under both edges. Secure the second stop the same way. Check both before every test.','ADULT   /   See build pages 8–15 and 29. Guard open ends until blocked.')
lesson('Can paper find an invisible gap?','06    /    Try a tool',gauge,
'Air is hard to see. Paper can show us the gap.',
'Adult uses calipers to measure 10 sheets. If 10 make 1 mm, 5 make half a millimetre. Check your paper!',
'Adult slides a measured paper stack in from the train end. Keep it flat. Try a thicker stack until it just resists. Record the last easy fit. If the car lifts, try again.','MEASURE   /   Use short, narrow paper strips. Take them out before moving.')
lesson('Why check four places?','07    /    Look for tilt',corners,
'One end might float while the other rubs. Check four corners.',
'Centre the train. Adult checks under each end of both outer strips. Call out A, B, C, D.',
'Biggest gap minus smallest gap. Try 1.5 − 1 = 0.5 mm. More than 0.5 mm means too much tilt.','TRY THE MATH   /   Read 0.5 as one half.')
def table(headers,rows,widths):
 for j,row in enumerate([headers]+rows):
  y=432-42*j;x=32
  for w,s in zip(widths,row):
   box(x,y,w-2,40,navy if j==0 else (ice if j%2 else mint),3)
   txt(x+9,y+14,s,15,snow if j==0 else navy,width=w-19);x+=w
page('My floating test','08    /    Record your evidence')
table(['Train in the middle','Mass (g)','A (mm)','B (mm)','C (mm)','D (mm)','Biggest gap − smallest'],[[s]+['']*6 for s in ['Empty car','Two opposite riders','Four riders','Four + two baskets','Same full load again','250 g adult test','After one change']],[174,80,75,75,75,75,174])
end('ONE CHANGE AT A TIME','Use the same car, place and paper. Adult adds riders in diagonal pairs. Write zero if it touches. If a gap fails the checks on page 9, stop and use page 13.')
lesson('Is it safe to try a glide?','09    /    Check first',gauge,
'Aim for 1–2 mm. Stop below 0.5 or above 3.5 mm. Tilt limit is 0.5 mm.',
'Adult checks hooks have 1 mm free. Wheels spin. Screws stay put. Stops hold.',
'Repeat with the loaded train 35 mm left and 35 mm right of centre. Try the same four corners. Keep every gap inside the limits. Write the numbers on page 11.','MOVE THE TEST   /   Does it still work away from the middle?')
lesson('Can the wheels stop the bumps?','10    /    Watch closely',wheel,
'These wheels roll along the sides. Watch them when they touch.',
'Adult marks each wheel with a dot. Does the dot move? A wheel with air beside it can stay still.',
'Watch for a dot that stays still while its wheel rubs, repeated side knocks or a stuck car at the join. Stop if you see any. Check the axle marks after each run.','DETECTIVE JOB   /   Light rolling contact is OK.')
page('My track map','11    /    Four riders and two baskets')
table(['Train centre','A (mm)','B (mm)','C (mm)','D (mm)','Any bumps?'],[[s]+['']*5 for s in ['35 mm left of join','Right at the join','35 mm right of join']],[181,90,90,90,90,187])
txt(37,276,'My first ten trips',21,blue)
for k in range(10):
 box(34+73*k,196,64,59,ice);txt(40+73*k,235,str(k+1),13,blue)
end('GO TO PAGE 12 BEFORE TICKING THESE BOXES','Circle any run that bumped. Where did it happen? __________________________________________')
lesson('Ready for a tiny trip?','12    /    Repeat the test',running,
'One glide might be luck. Can we do ten?',
'Full load. Adult guides a slow glide between marks and back. Tick page 11. Stop at any scrape.',
'After 10 good trips, recheck screws, rollers and gaps. Try 50 in all. Tick each extra group of ten.      [   ]      [   ]      [   ]      [   ]','COUNT   /   How many one-way glides make ten return trips?')
lesson('What if it bumps or scrapes?','13    /    Fix one thing','art/axles.png',
'Bump at the join? Line up the beams. One low corner? Centre the load.',
'All low? Check the magnet faces. All high? Check the hooks. Change one thing. Try again.',
'Adult removes the car before wheel changes. Start at 9 mm. Tight after alignment? Try 8.7 mm. Too much play? Try 9.2 mm. Fit four alike. Repeat the gap test.','GROWN-UP CHECK   /   Loose axle or shifted magnet? Stop and secure it first.')
lesson('Can we lift a quarter kilogram?','14    /    Adult challenge',balance,
'250 g is a quarter of 1,000 g. Count the train too!',
'Adult removes the car, shell, doors, baskets and riders. Centre a level card tray on seat backs. Secure sealed sand bags to it.',
'Weigh base, tray and bags together. Refit base and both stops. Centre tray. Stay still. Skip lower totals. Stop if unstable or outside page 9 limits.','ADULT   /   Keep the car still. Never load the loose roof. No loose sand.')
page('My lift challenge','15    /    Adult challenge')
table(['Total goal','Actual (g)','A (mm)','B (mm)','C (mm)','D (mm)','Passed page 9?'],[[str(g)+' g']+['']*6 for g in [150,175,200,225,250]],[118,102,82,82,82,82,180])
para(37,203,'At 250 g aim for at least 1 mm at every corner. Keep the page 9 limits. Leave untested rows blank.',711,17)
end('WHAT DID YOU FIND?','Last good mass ______ g       Reached 250 g with at least 1 mm?    Yes   /   No   /   Did not try')
page('Oliver’s lab report','16    /    Explain your discovery')
for j,s in enumerate(['My first guess was …','The smallest gap on my full train was …','One thing I changed was …','My evidence says the train …']):
 y=446-j*81;txt(37,y,s,18,blue);line(37,y-43,749,y-43,grey,1)
end('DECIDE TOGETHER','Build the full line only after the actual loaded car passes the gap and travel checks. The 250 g goal is separate. Repeat the checks on the long rails before play.')
c.save()

# Picture book
def forces(mode):
 def draw():
  dot(223,314,16,navy)
  arrow(223,331,223,411,sea);arrow(223,297,223,217,red)
  txt(194,430,'LIFT',17,sea);txt(180,186,'WEIGHT',17,red)
  if mode:
   arrow(242,314,372,314,blue);arrow(204,314,148 if mode==1 else 74,314,red)
   txt(300,337,'PUSH',16,blue);txt(72,337,'DRAG',16,red)
 return draw
def tiles():
 for i in range(5):
  box(59+i*67,332,60,62,blue);txt(71+i*67,357,'50 g',17,snow)
 txt(83,272,'5 × 50 g = 250 g',29,blue);txt(91,216,'About 2.5 newtons',21)
def tilt():
 line(68,305,376,254,blue,11)
 for x,y in [(126,316),(325,283),(325,317)]:box(x-15,y,30,30,gold,4)
 line(225,277,199,232);line(225,277,251,232);line(199,232,251,232)
 arrow(125,305,125,253,red);arrow(326,268,326,182,red)
 txt(92,406,'1 rider',18);txt(284,406,'2 riders',18)
def poles():
 for j in range(2):
  y=360-j*133
  for k,x in enumerate([59,252]):
   rev=j==0 and k==1
   for i in range(2):
    north=(i==1)!=rev
    box(x+i*58,y,58,48,red if north else blue,2);txt(x+21+i*58,y+16,'N' if north else 'S',18,snow)
  for k in [-1,1]:arrow(214+k*(11 if not j else 67),y-22,214+k*(67 if not j else 11),y-22)
  txt(194,y+17,'push' if not j else 'pull',16)
def coil():
 box(80,290,282,48,grey)
 for x in range(114,331,30):
  c.setLineWidth(6);c.setStrokeColor(HexColor(red));c.ellipse(x-13,258,x+13,368)
 arrow(65,390,153,390,red);txt(171,384,'current',19,red)
 arrow(99,313,349,313,blue);txt(143,213,'magnetic field',18,blue)
def induction():
 box(75,306,125,48,blue,5);box(137,306,63,48,red,5)
 txt(98,323,'S',19,snow);txt(160,323,'N',19,snow)
 arrow(102,385,221,385,blue)
 for x in [256,275,294]:
  c.setStrokeColor(HexColor(sea));c.setLineWidth(5);c.ellipse(x-20,236,x+20,398)
 txt(84,211,'Moving magnet',16,blue)
 txt(248,211,'Wire loops',16,sea)
def braking():
 box(61,237,330,67,grey)
 box(156,324,120,62,blue);box(216,324,60,62,red)
 arrow(231,412,342,412,blue);txt(121,405,'motion',18,blue)
 arrow(146,352,86,352,red);txt(68,328,'brake',16,red)
 for x in [168,268]:
  c.setStrokeColor(HexColor(sea));c.setLineWidth(4);c.ellipse(x-32,253,x+32,289)
 txt(117,197,'Metal brake plate',20)
def eddy():
 for x in [146,284]:box(x,187,15,250,'#b96b37',3)
 for y in (246,375):
  c.setLineWidth(4);c.setStrokeColor(HexColor(sea));c.ellipse(123,y-13,318,y+13)
  arrow(205,y-13,239,y-13,sea) if y<300 else arrow(239,y-13,205,y-13,sea)
 box(192,312,60,36,red);box(192,276,60,36,blue)
 txt(215,322,'N',16,snow);txt(215,287,'S',16,snow)
 arrow(98,357,98,236,red);txt(56,383,'fall',17,red)
 arrow(348,288,348,353,sea);txt(327,259,'brake',16,sea)
 txt(174,196,'copper pipe',16)
def ems():
 box(188,184,75,145,grey);box(100,305,248,30,navy)
 box(63,244,22,137,blue);box(363,244,22,137,blue)
 for x in (63,307):box(x,244,78,26,blue);box(x+18,270,51,18,red)
 for x in (117,332):arrow(x,281,x,303,sea)
 car(63,362,322);txt(179,314,'steel rail',15,snow)
 txt(78,201,'pull up',17,sea);txt(298,201,'pull up',17,sea)
def eds():
 box(67,203,311,26,navy)
 for x in [67,352]:box(x,208,26,202,navy)
 for x in [95,332]:
  for y in [270,321]:box(x,y,19,40,gold,4)
 car(137,285,171)
 for x in [153,286]:arrow(x,251,x,280,sea)
 arrow(112,302,132,302);arrow(331,302,311,302)
 txt(158,379,'guide coils',18)
def motor():
 for j in range(2):
  y=339-128*j
  car(74+105*j,y,123)
  for i in range(6):box(60+56*i,y-30,48,22,[blue,red,grey][(i-2*j)%3],3)
  arrow(212+j*102,y+24,295+j*102,y+24)
 txt(67,421,'Watch the red pattern.',17)
begin('Train-Science','Oliver’s train science')
lesson('How does a train fly so low?','01    /    Three jobs','../sharp.png','Lift holds it up. Guides keep it straight. A push gets it moving.','Our magnets do one job. Our four little wheels do another. Your hand does the last one.','Point to a part for each job.')
lesson('Which ends will push?','02    /    Magnets',poles,'Every magnet has two poles. N means north. S means south.','Same poles push apart. Different poles pull together.','Cover the arrows. Predict each pair. What would S and S do?')
lesson('Which faces go together?','03    /    Our track',polarity,'A and B name the two faces. We can label them without knowing which is north.','A meets A. B meets B. Each lane pushes up. Flip BOTH middle strips so B faces B.','Trace the three pairs. Turn just one strip in your imagination. What goes wrong?')
lesson('Draw the invisible pushes','04    /    Free-body diagrams',forces(0),'Pretend the train is one dot. Draw an arrow for each push or pull on it.','This is a free-body diagram. Magnets push up. Earth pulls down. Equal arrows balance.','Copy the dot and arrows. Which way would the train start moving if lift won?')
lesson('How much push is enough?','05    /    Mass and weight',tiles,'Grams tell us mass. Newtons tell us force. Earth pulls on 100 g with about 1 newton.','Count by 50s. At 250 g the train needs about 2½ newtons of lift to hover.','200 g needs about ___ newtons. Add 50 g. How much extra lift is needed?')
lesson('Why does the gap shrink?','06    /    A new balance',gauge,'Add a rider. Weight wins for a moment. The train sinks a little.','Closer magnets push harder. The train can settle at a smaller gap. Too much mass? It touches down.','Compare your empty and full gaps on workbook page 8. Did your train agree?')
lesson('Can a balanced train move?','07    /    Four forces',forces(1),'Up and down balance. Look sideways. The longer arrow wins.','Imagine 3 units of push and 1 of drag. 3 − 1 = 2 units to the right. Drag slows motion.','After your hand lets go, erase the push. Which arrow slows the train?')
lesson('Why sit in pairs?','08    /    Turning forces',tilt,'Think of a seesaw. A load far from the middle has more turning power. Scientists call it torque.','One rider two steps out can balance two equal riders one step out. 1 × 2 = 2 × 1.','Draw the balanced seesaw. Where would you put a fourth rider?')
lesson('Why have wheels on a maglev?','09    /    Side forces',wheel,'Our magnets lift. They can also slip sideways. The rail pushes a touching wheel back.','A rolling wheel helps prevent scraping. Hooks under the rail catch a big tilt.','Find all four wheels. If the train drifts left, which way should the rail push?')
lesson('Can electricity make a magnet?','10    /    E & M',coil,'E is electricity. M is magnetism. Moving electric charge is a current.','Current makes a magnetic field around a wire. Coil the wire. The turns help each other make an electromagnet.','Imagine reversing the current. The poles swap! Trace the blue arrow backwards.')
lesson('Can a magnet make electricity?','11    /    Induction',induction,'Picture a loop of wire. Move a magnet towards it. The magnetic field through the loop changes.','That change can drive a current around the loop. This is induction. Pull away and the current reverses.','Imagine holding the magnet still. Would a steady field keep making current?')
lesson('Why does the magnet fall slowly?','12    /    Eddy currents',eddy,'Imagine a magnet falling inside a copper pipe. Little loops of current swirl in the copper.','These eddy currents make fields that fight the fall. Some energy warms the pipe. The magnet still falls.','Point to the braking arrow. Our plastic track cannot make those copper current loops.')
lesson('A brake with no rubbing','13    /    Braking',braking,'Move a magnet past a metal plate that carries current easily. The same swirls can slow a train.','Slow down and the braking gets weaker. At rest there is no motion to make swirls.','Why do we still need a gate? Draw a stop sign where our train should wait.')
lesson('Hang on to the rail','14    /    Real trains • EMS',ems,'Some trains wrap arms under a steel rail. Electromagnets on the arms pull up towards it.','Sensors measure the gap. A controller adjusts the pull many times each second. This is electromagnetic suspension.','Trace the blue arms. If the gap gets too small, should the controller pull harder or less?')
lesson('Float between two walls','15    /    Real trains • EDS',eds,'Japan’s SCMAGLEV starts on wheels. Strong magnets on the moving train induce currents in coils along the walls.','At speed, magnetic forces lift and centre it. This is electrodynamic suspension. Its magnets are kept very cold.','Which train can float while still? Our model or the Japanese design?')
lesson('A motor stretched down the track','16    /    Linear motors',motor,'The coils stay put. Electric power moves the pattern of magnetic poles along the track.','The moving field pulls from ahead and pushes from behind. It does the job your hand does.','Trace the red pattern in the two pictures. How could the train go backwards?')
page('Check your ideas','17    /    Answer key')
table(['Page','What to look for'],[[a,b] for a,b in [
('2–3','Two south poles push. Flip just one face and that lane pulls.'),
('4–6','Up. About 2 N, then ½ N more. A heavier train usually rides lower.'),
('7','Drag points left. Balanced forces also allow steady motion.'),
('8–9','Put the fourth rider at the pivot. A left drift needs a right push.'),
('10–11','Reverse the current to swap poles. A steady field induces no current here.'),
('12–13','The brake points up. A gate can hold a stopped train.'),
('14–15','Pull less. Our model can hover at rest if the magnets are strong enough.'),
('16','Reverse the travelling pattern.')]], [85,643])
end('YOUR INVENTION','Draw a new train. Label its lift, guide, motor and brake. What would you test first?')
page('Explore with a grown-up','18    /    Tap a blue title')
for i,(name,url,sub) in enumerate([
 ('Oliver Express simulator','https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/','Change one thing. Watch the gap.'),
 ('University of Iowa    /    Lenz’s law','https://instructional-resources.physics.uiowa.edu/5k2025-lenzs-law-tubes-and-magnets','See why a magnet falls slowly in a metal tube.'),
 ('Federal Railroad Administration    /    Transrapid','https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/4014/DOT-FRA-ORD-92-02.pdf','An adult reference on magnetic suspension.'),
 ('Northeast Maglev    /    SCMAGLEV','https://northeastmaglev.com/project/technology/','Meet the magnets and coils in a real guideway.'),
 ('Health Canada    /    Magnet safety','https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html','Leave magnets and small parts to a grown-up.')]):
 y=439-61*i;txt(35,y,name,18,blue);txt(36,y-22,sub,15,navy,'R');c.linkURL(url,(35,y-23,741,y+20))
end('REMEMBER','The drawings explain ideas. The bench test tells us what our own train can do.')
c.save()
