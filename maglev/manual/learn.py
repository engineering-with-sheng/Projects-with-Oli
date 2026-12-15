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
 c=canvas.Canvas(str(out/(file+'.pdf')),pagesize=(792,612));book=title;c.setTitle(title);c.setAuthor(credit)
def page(title,section):
 n=c.getPageNumber();key=str(n);c.bookmarkPage(key);c.addOutlineEntry(title,key)
 box(0,558,792,54,navy,0);txt(32,578,book.upper(),15,snow);txt(478,578,section.upper(),14,gold,width=273)
 txt(32,504,title,32,width=720)
 line(32,38,760,38,grey,1);txt(33,16,credit,11,blue);txt(250,16,notice,10,navy,'R')
 txt(731,16,'%02d'%n,14)
def end(label,t):
 box(32,54,728,87,mint)
 txt(47,110,label,14,sea)
 assert para(47,86,t,696,16)>39,(c.getPageNumber(),t)
 c.showPage()
from plates import plate,section,local,label,credit,notice
def lesson(title,tag,art,a,b,action,task='YOUR TURN'):
 page(title,tag)
 n=c.getPageNumber()
 test='bench' in book
 if test:
  key={1:'hero',2:'stack',3:'rig',4:'scale',5:'pairs',6:'paper',7:'plan',9:'limits',10:'underside',12:'testcar',13:'wheelcut',14:'weights'}[n]
 else:
  key={1:'hero',2:'poles3',3:'pairs',4:'fbd',5:'masses',6:'ride',7:'drive',8:'torque',9:'wheelcut',10:'coil3',11:'induction3',12:'pipe',13:'brake3',14:'ems3',15:'eds3',16:'motor3'}.get(n,art)
 draw(key)
 y=para(494,444,a,263,18,blue,'B')
 y=para(494,y-12,b,263,16.8)
 assert y>142,(n,y)
 end(task,action)
def fbd(drive):
 plate(c,'whole',44,307,203,False)
 txt(89,313,'The whole train',14,blue)
 arrow(151,277,213,277,sea)
 txt(52,230,'Draw it as a dot.',15,sea)
 dot(314,316,10,navy)
 for y,co in [(416,sea),(216,red)]:arrow(314,316,314,y,co)
 dot(314,316,7,navy)
 txt(298,433,'Lift',17,sea);txt(289,185,'Weight',17,red)
 if drive:
  arrow(314,316,269,316,red);arrow(314,316,449,316,blue);dot(314,316,7,navy)
  txt(250,287,'Drag',15,red);txt(389,333,'Push',15,blue)
  txt(261,332,'1',13,red);txt(433,296,'3',13,blue)
def draw(k):
 if k in ['fbd','drive']:return fbd(k=='drive')
 if k=='pairs':
  section(c,'guide',249,293,5.7,3.1)
  for x,m in zip([118,249,380],'ABA'):
   for y,t in [(437,368),(189,319)]:
    line(x,y,x,t,navy,1.1);dot(x,t,2.6,navy)
    label(c,x-11,y-7,m)
  txt(36,435,'Car',14,blue);txt(36,186,'Rail',14,blue)
  return
 if k=='ride':
  for y,g,title in [(389,3.2,'Light'),(246,1,'Heavy')]:
   section(c,'guide',280,y,3.95,g)
   txt(36,y,title,15,blue)
   arrow(70,y+28,133,y+(7.6+g*.5)*3.95,sea)
  return
 if k=='paper':
  local(c,'guide',37,170,417,285,310,249,11,2.6)
  box(81,337,313,16,gold,1)
  txt(145,339,'Paper gauge',12)
  txt(67,431,'Shoe',16,blue);txt(338,192,'Beam',16,blue)
  return
 if k=='limits':
  section(c,'guide',249,286,5.6,2)
  txt(44,436,'Air gap',16,blue);arrow(88,427,155,334,sea)
  txt(338,184,'Hook gap',16,blue);arrow(380,205,403,272,sea)
  return
 if k=='cut':
  section(c,'body',248,317,5,2)
  return
 if k=='play':
  local(c,'bolt',36,165,428,305,256,312,19,2)
  txt(39,402,'Threaded tab',15,blue);line(143,406,227,427)
  txt(39,283,'Wheel',15,sea);line(93,286,202,284)
  txt(389,272,'Axle',15,navy);line(385,277,258,277)
  txt(39,185,'Screw head',15,blue);line(132,190,228,190)
  return
 if k=='clear':
  for j,(r,col) in enumerate([(102,sea),(56,snow),(50,navy)]):dot(247,315,r,col)
  txt(211,307,'3.0 mm',19,snow)
  txt(42,444,'3.3 mm hole',17,blue);line(122,431,213,355);dot(213,355,3,gold)
  txt(323,190,'0.15 mm',17,blue);line(345,207,286,279);dot(286,279,3,gold)
  return
 if k=='guidegap':
  local(c,'wheel',32,161,430,306,212,270,14,2)
  txt(37,448,'Wheel',14,sea);txt(350,448,'Shoe',14,blue);line(63,440,106,309,sea,1.4);dot(106,309,3,gold);line(363,442,231,363,blue,1.4);dot(231,363,3,blue)
  txt(303,169,'Rail',16,navy)
  return
 if k=='third':
  from figures import cad
  # The three small views are taken from the same shoe used in the drawings.
  c.drawImage('art/views.png',33,170,432,288,preserveAspectRatio=True)
  return
 plate(c,k,34,163,430)
 if k=='scale':label(c,168,186,'Example     208 g',15)
 if k=='masses':txt(122,181,'5 × 50 g = 250 g',22,blue)
 if k=='testcar':
  arrow(205,419,313,419,sea);arrow(313,194,205,194,blue)
 if k=='underside':txt(169,152,'View from below',13,blue)


begin('Bench-Test','Oliver’s bench test')
lesson('Can we make a train float?','01    /    Start here',None,
'A bench test is a small tryout on a worktable before a big build.',
'Can four riders and two baskets float without scraping? You test. A grown-up helps.',
'Circle your guess.     Float     /     Touch     /     Unsure       My name __________________','MAKE A GUESS   /   It is OK to change your mind.')
lesson('What belongs on our test table?','02    /    Collect the kit',None,
'Build pages 7–13 and 29 first. Count 4 riders, 2 baskets and 2 beams. Find a pencil.',
'Adult brings the car, board, ruler, paper, scale and calipers to measure thin gaps.',
'Adult handles magnets, screws, small parts, cutting, drilling and clamps. Keep scraps locked away. Suspected swallowed magnet? Seek medical help immediately.','GROWN-UP CHECK   /   Work together throughout.')
lesson('Why make a short track?','03    /    Adult setup',None,
'150 mm + 150 mm = 300 mm. Two beams make one join.',
'Adult uses build pages 17–20. Fix the middle beams with 4 screws. Holes face away from the platform. Align the join.',
'Use a level surface. Have two clamps and two flat wood stops at least 100 mm wide and 45 mm high ready. Check wheel fit on bare track before adding magnets.','ADULT   /   Reuse the long board and the middle four T marks.')
lesson('How heavy is our train?','04    /    Measure',None,
'g means grams. A scale measures mass.',
'Weigh the car with doors and roof. Add all riders and baskets. Weigh again. The picture is an example.',
'Empty ______ g     With everybody ______ g     How many grams did you add? ______ g','WRITE YOUR OWN NUMBERS   /   Use a scale that reads to 1 g.')
lesson('Can you read the magnet code?','05    /    Adult setup',None,
'Read across. A, B, A. Same letters face each other.',
'Adult feeds three 296 mm strips into the fixed beams. Leave 2 mm at each end.',
'Clamp a stop flush across one end to cover every tunnel. Adult slides the car on, hooks under both edges. Secure the second stop the same way. Check both before every test.','ADULT   /   See build pages 8–15 and 29. Guard open ends until blocked.')
lesson('Can paper find an invisible gap?','06    /    Try a tool',None,
'Air is hard to see. Paper can show us the gap.',
'Adult uses calipers to measure 10 sheets. If 10 make 1 mm, 5 make half a millimetre. Check your paper!',
'Adult slides a measured paper stack in from the train end. Keep it flat. Try a thicker stack until it just resists. Record the last easy fit. If the car lifts, try again.','MEASURE   /   Use short, narrow paper strips. Take them out before moving.')
lesson('Why check four places?','07    /    Look for tilt',None,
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
lesson('Is it safe to try a glide?','09    /    Check first',None,
'Aim for 1–2 mm. Stop below 0.5 or above 3.5 mm. Tilt limit is 0.5 mm.',
'Adult checks hooks have 1 mm free. Wheels spin. Screws stay put. Stops hold.',
'Repeat with the loaded train 35 mm left and 35 mm right of centre. Try the same four corners. Keep every gap inside the limits. Write the numbers on page 11.','MOVE THE TEST   /   Does it still work away from the middle?')
lesson('Can the wheels stop the bumps?','10    /    Watch closely',None,
'These wheels roll along the sides. Watch them when they touch.',
'Adult marks each wheel with a dot. Does the dot move? A wheel with air beside it can stay still.',
'Watch for a dot that stays still while its wheel rubs, repeated side knocks or a stuck car at the join. Stop if you see any. Check the axle marks after each run.','DETECTIVE JOB   /   Light rolling contact is OK.')
page('My track map','11    /    Four riders and two baskets')
table(['Train centre','A (mm)','B (mm)','C (mm)','D (mm)','Any bumps?'],[[s]+['']*5 for s in ['35 mm left of join','Right at the join','35 mm right of join']],[181,90,90,90,90,187])
txt(37,276,'My first ten trips',21,blue)
for k in range(10):
 box(34+73*k,196,64,59,ice);txt(40+73*k,235,str(k+1),13,blue)
end('GO TO PAGE 12 BEFORE TICKING THESE BOXES','Circle any run that bumped. Where did it happen? __________________________________________')
lesson('Ready for a tiny trip?','12    /    Repeat the test',None,
'One glide might be luck. Can we do ten?',
'Full load. Adult guides a slow glide between marks and back. Tick page 11. Stop at any scrape.',
'After 10 good trips, recheck screws, rollers and gaps. Try 50 in all. Tick each extra group of ten.      [   ]      [   ]      [   ]      [   ]','COUNT   /   How many one-way glides make ten return trips?')
lesson('What if it bumps or scrapes?','13    /    Fix one thing',None,
'Bump at the join? Line up the beams. One low corner? Centre the load.',
'All low? Check the magnet faces. All high? Check the hooks. Change one thing. Try again.',
'Adult removes the car before wheel changes. Start at 9 mm. Tight after alignment? Try 8.7 mm. Too much play? Try 9.2 mm. Fit four alike. Repeat the gap test.','GROWN-UP CHECK   /   Loose axle or shifted magnet? Stop and secure it first.')
lesson('Can we lift a quarter kilogram?','14    /    Adult challenge',None,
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
begin('Train-Science','Oliver’s train science')
lesson('How does a train fly so low?','01    /    Three jobs',None,'Lift holds it up. Guides keep it straight. A push gets it moving.','Our magnets do one job. Our four little wheels do another. Your hand does the last one.','Point to a part for each job.')
lesson('Which ends will push?','02    /    Magnets',None,'Every magnet has two poles. N means north. S means south.','Same poles push apart. Different poles pull together.','Cover the arrows. Predict each pair. What would S and S do?')
lesson('Which faces go together?','03    /    Our track',None,'A and B name the two faces. We can label them without knowing which is north.','A meets A. B meets B. Each lane pushes up. Flip BOTH middle strips so B faces B.','Trace the three pairs. Turn just one strip in your imagination. What goes wrong?')
lesson('Draw the invisible pushes','04    /    Free-body diagrams',None,'A free-body diagram shows the forces on one thing. Draw the train as a dot.','Draw each force as an arrow. Magnets push up. Earth pulls down. Equal opposite forces balance.','Copy the dot and arrows. Which way would the train start moving if lift won?')
lesson('How much push is enough?','05    /    Mass and weight',None,'Grams tell us mass. Newtons tell us force. Earth pulls on 100 g with about 1 newton.','Count by 50s. At 250 g the train needs about 2½ newtons of lift to hover.','200 g needs about ___ newtons. Add 50 g. How much extra lift is needed?')
lesson('Why does the gap shrink?','06    /    A new balance',None,'Add a rider. Weight wins for a moment. The train sinks a little.','Closer magnets push harder. The train can settle at a smaller gap. Too much mass? It touches down.','Compare your empty and full gaps on workbook page 8. Did your train agree?')
lesson('Which way will it speed up?','07    /    Four forces',None,'Up and down balance. Look sideways. Compare the arrow lengths.','Imagine 3 units of push and 1 of drag. 3 − 1 = 2 units to the right. Drag slows motion.','After your hand lets go, erase the push. Which arrow slows the train?')
lesson('Why sit in pairs?','08    /    Turning forces',None,'Think of a seesaw. A load far from the middle has more turning power. Scientists call it torque.','One rider two steps out can balance two equal riders one step out. 1 × 2 = 2 × 1.','Draw the balanced seesaw. Where would you put a fourth rider?')
lesson('Why have wheels on a maglev?','09    /    Side forces',None,'Our magnets lift. They can also slip sideways. The rail pushes a touching wheel back.','A rolling wheel helps prevent scraping. Hooks under the rail catch a big tilt.','Find all four wheels. If the train drifts left, which way should the rail push?')
lesson('Can electricity make a magnet?','10    /    E & M',None,'E is electricity. M is magnetism. Moving electric charge is a current.','Current makes a magnetic field around a wire. Coil the wire. The turns help each other make an electromagnet.','Imagine reversing the current. The poles swap! Trace the blue arrow backwards.')
lesson('Can a magnet make electricity?','11    /    Induction',None,'Picture a loop of wire. Move a magnet towards it. The magnetic field through the loop changes.','That change can drive a current around the loop. This is induction. Pull away and the current reverses.','Imagine holding the magnet still. Would a steady field keep making current?')
lesson('Why does the magnet fall slowly?','12    /    Eddy currents',None,'Imagine a magnet falling inside a copper pipe. Little loops of current swirl in the copper.','These eddy currents make fields that fight the fall. Some energy warms the pipe. The magnet still falls.','Point to the braking arrow. Our plastic track cannot make those copper current loops.')
lesson('A brake with no rubbing','13    /    Braking',None,'Move a magnet past a metal plate that carries current easily. The same swirls can slow a train.','Slow down and the braking gets weaker. At rest there is no motion to make swirls.','Why do we still need a gate? Draw a stop sign where our train should wait.')
lesson('Hang on to the rail','14    /    Real trains • EMS',None,'Some trains wrap arms under a steel rail. Electromagnets on the arms pull up towards it.','Sensors measure the gap. A controller adjusts the pull many times each second. This is electromagnetic suspension.','Trace the blue arms. If the gap gets too small, should the controller pull harder or less?')
lesson('Float between two walls','15    /    Real trains • EDS',None,'Japan’s SCMAGLEV starts on wheels. Strong magnets on the moving train induce currents in coils along the walls.','At speed, magnetic forces lift and centre it. This is electrodynamic suspension. Its magnets are kept very cold.','Which train can float while still? Our model or the Japanese design?')
lesson('A motor stretched down the track','16    /    Linear motors',None,'The coils stay put. Electric power moves the pattern of magnetic poles along the track.','The moving field pulls from ahead and pushes from behind. It does the job your hand does.','Trace the red pattern in the two pictures. How could the train go backwards?')
lesson('How can we see inside?','17    /    Cross sections','cut','Imagine a slice through the seats.','Slanted lines mean solid material here. White means space. Follow the thin white gap above the track.','Find two riders, three pairs of magnets and two hooks.')
lesson('How does a printer build a train?','18    /    3D printing','nozzle','A warm nozzle draws a line of soft plastic.','Lines join to make a layer. The printer stacks layers. At 0.20 mm each, five layers make 1 mm.','Ten layers make how many millimetres? Let a grown-up run the printer.')
lesson('Why print nose first?','19    /    Print direction','print3','Turn the shell on its nose. Now the roof grows like a wall.','A wide, thin brim helps the tall print stay on the bed. The yellow line shows the newest layer.','Our cover is 174 mm long. Will it fit upright in 180 mm? How much room is left?')
lesson('Why point the top of a window?','20    /    Design for printing','arch3','Each new line needs a place to land.','A sloping edge reaches out a little at a time. At 45 degrees, go up one step and across one step.','Trace each side of the arch to the tip. Where does the last line rest?')
lesson('Why build in pieces?','21    /    Design for assembly','stack','Keep things together when they stay together. Let moving parts stay separate.','The roof and nose print together. The doors slide. The wheels spin. The deck traps the magnets.','Count the car prints. One shell + one deck + one shoe + two doors + four wheels.')
lesson('What keeps a wheel free?','22    /    Clearance','clear','Clearance means room to move.','The hole is 3.3 mm across. The axle is 3.0 mm. That leaves 0.3 mm to share. Half on each side is 0.15 mm.','Point to the white ring. Why might a rough hole stop the wheel?')
lesson('Which part should turn?','23    /    Axle section','play','The screw grips the tab. Only the wheel turns.','Leave 0.20 mm of room along the screw. A grown-up checks the gap with a paper gauge.','Draw a dot on the wheel and one on the screw. Which dot should move?')
lesson('What stops a sideways bump?','24    /    Side clearance','guidegap','The roller should reach the track before the wall does.','The wheel starts 0.25 mm from the rail. The shoe wall has 1 mm. The real fit depends on the print.','How many quarter millimetres fit in 1 mm? Check the wheel on bare track.')
lesson('How does the gate work?','25    /    Levers','gate3','The pivot is the turning point. The pin is the lock.','A grown-up lifts the pin. A gentle push on the long handle swings the stop. The pin drops back in.','Point to the pivot. Where is pushing easiest, near the pivot or far away?')
lesson('What holds the gate together?','26    /    Fasteners','pivotcut','The bolt goes through the moving arm and into a nut.','The washer spreads the push under the bolt head. If the arm is squeezed too hard, it sticks.','Trace the bolt from its head to the hidden nut. Can you find the yellow washer?')
lesson('One part, three views','27    /    Reading a drawing','third','Look down. Look straight ahead. Look from the right.','In third-angle projection the top view sits above the front. The right view sits to its right. Dashes show hidden edges.','Find the same end of the shoe in two views. Compare sheet OE-005.')
page('Check your new ideas','28    /    Answer key')
table(['Page','What to look for'],[[a,b] for a,b in [
('17','The white gap separates the moving shoe and the fixed beam.'),
('18–19','10 layers make 2 mm. The upright shell has 6 mm to spare.'),
('20–21','The tip rests on the slopes. The car has 9 printed parts.'),
('22–23','Bumps steal clearance. Only the wheel dot should move.'),
('24','Four quarters make one whole millimetre.'),
('25','Push far from the pivot for more turning power.'),
('26','The nut sits in a pocket under the block.'),
('27','Match the same four wheel tabs in the top and front views.')]], [85,643])
end('YOUR DESIGN','Draw one change. Show a friend how to print it, fit it and test it.')


page('Check your ideas','29    /    Answer key')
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
page('Explore with a grown-up','30    /    Tap a blue title')
for i,(name,url,sub) in enumerate([
 ('Oliver Express simulator','https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/','Change one thing. Watch the gap.'),
 ('University of Iowa    /    Lenz’s law','https://instructional-resources.physics.uiowa.edu/5k2025-lenzs-law-tubes-and-magnets','See why a magnet falls slowly in a metal tube.'),
 ('Federal Railroad Administration    /    Transrapid','https://railroads.dot.gov/sites/fra.dot.gov/files/fra_net/4014/DOT-FRA-ORD-92-02.pdf','An adult reference on magnetic suspension.'),
 ('Northeast Maglev    /    SCMAGLEV','https://northeastmaglev.com/project/technology/','Meet the magnets and coils in a real guideway.'),
 ('Health Canada    /    Magnet safety','https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html','Leave magnets and small parts to a grown-up.')]):
 y=439-61*i;txt(35,y,name,18,blue);txt(36,y-22,sub,15,navy,'R');c.linkURL(url,(35,y-23,741,y+20))
end('REMEMBER','The drawings explain ideas. The bench test tells us what our own train can do.')
c.save()
