from plates import plate,credit,notice,local,section
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from collections import OrderedDict
D=Path('..')
O=Path('../../robot-sim/public/oliver')
bom={'shell':1,'deck':1,'shoe':1,'door':2,'track':4,'pivot':2,'lever':2,'buffer':1,'buffer-left':1,'platform':1,'passenger':4,'crate':2,'roller':4}
assert set(bom)|{'roller-loose','roller-close'}=={p.stem for p in D.glob('*.stl')}
print(sum(bom.values()))
checklist='Design by Sheng Qi and Oliver\nFor educational purposes only. Not for use on a real engineering project.\nR3 • Three lanes • Do not mix with two-lane parts or templates. Fit four rollers per page 29. Optional-fit replaces the standard set only if needed.\nChoose Shared plus either Curved or Sharp. Do not print both styles.\nOnly the single-piece shell changes.\nOLIVER EXPRESS  |  Print in mm, 100%, one material, supports off.\nCheck the 150 mm track and 174 mm shell. Add brims to tall prints.\nUse the supplied rotations. Arrange as independent objects.\nAdult supervises tools and all magnets. See Oliver-Express.pdf.\n\n'+''.join(f'[ ]   {v} x {k}.stl\n' for k,v in bom.items())
(D/'PRINT.txt').write_text(checklist)
with ZipFile(O/'Oliver-STLs.zip','w',ZIP_DEFLATED) as z:
    for k in bom:
        folder='Curved' if (D/'sharp'/(k+'.stl')).exists() else 'Shared'
        z.write(D/(k+'.stl'),folder+'/'+k+'.stl')
        if folder=='Curved':z.write(D/'sharp'/(k+'.stl'),'Sharp/'+k+'.stl')
    for name in ['roller-loose','roller-close']:
        z.write(D/(name+'.stl'),'Optional-fit/'+name+'.stl')
    z.writestr('PRINT.txt',checklist)
sources=[
('Maglev strip   /   CHUNNIAO · Snapklik Canada','https://snapklik.com/en-ca/product/monopolar-magnetic-tape-1-2-for-maglev-train-science-project-replacement-thickness-0-12-inches-length-10-feet/0UPY4PZ7CAP85'),
('PLA Basic   /   Bambu Lab Jade White · Canada Computers','https://www.canadacomputers.com/en/filaments/265695/bambu-lab-pla-basic-filament-jade-white-a00-w1-175-1000-spl.html'),
('PETG HF   /   Bambu Lab White · Canada Computers','https://www.canadacomputers.com/en/filaments/280678/bambu-lab-petg-hf-filament-white-g02-w0-175-1000-spl.html'),
('PETG HF   /   Bambu Lab technical sheet and drying guidance','https://store.bblcdn.com/s6/default/20423d7f839c4a66b9712508549c68b4/Bambu_PETG_HF_TDS.pdf'),
('M2 screws   /   Unique Bargains · Walmart Canada','https://www.walmart.ca/en/ip/Unique-Bargains-100-Pcs-M2-x-6mm-Stainless-Steel-Phillips-Round-Head-Self-Tapping-Screws-Bolts/3LUEZ2G8M2KW'),
('Board   /   1/2 inch particleboard · Home Depot Canada','https://www.homedepot.ca/product/alexandria-moulding-1-2-inch-x-24-inch-x-48-inch-particleboard-handy-panel/1000118324'),
('Board screws   /   #6 x 3/4 inch · Home Depot Canada','https://www.homedepot.ca/product/paulin--6-x-3-4-in-flat-head-square-drive-steel-wood-screws-zinc-plated-100pcs/1000141207'),
('Gate pins   /   M4 x 20 mm · Home Depot Canada','https://www.homedepot.ca/product/paulin-pan-square-machine-screw-m4-70-x-20-12pcs/1001588010'),
('A1 mini   /   Canadian price comparison · MakerDeals','https://makerdeals.ca/products/51'),
('Magnet safety   /   Health Canada','https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html'),
('Simulator, manual and print files   /   GitHub Pages','https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/')]
steps=[]
def step(*args):steps.append(args)
step('strip','Set three strips in the shoe','ADULT','1 shoe   /   2 × 132 mm and 1 × 70 mm',
'Fit rollers first (page 29). Turn pockets up. Place both long strips A DOWN.',
'Put the short centre strip B DOWN. B is the back of A.',
'Slide all three strips to the square ends. Check the magnets lie below the rim, away from the holes.')
step('deck','Join the deck and shoe','ADULT','1 deck   /   4 small M2 screws',
'Lower the seats onto the shoe. Line up the four holes. Keep all three strips flat.',
'Start all four screws by hand. Turn each a little at a time until just snug.',
'No magnet should be able to slip out. Stop if a screw tip shows, the plastic cracks or a hole strips.')
step('cargo','Fill the seats','OLIVER','Optional   /   4 passengers and 2 baskets',
'Put the four round feet in the seat sockets.',
'Lower the baskets into the two big spaces. Leave them empty for now.',
'Try one pair of riders at a time. Place them in opposite corners to balance the train.')
step('door','Stand up the doors','TEAM','2 matching sliding panels',
'Stand each door on its long edge. Put the finger opening near the top.',
'Place one on each side outside the seat guards and between the two end posts.',
'Keep the doors upright with your fingers until the shell comes down. They have no clips to bend.')
step('shell','Lower the whole shell','TEAM','1 shell   /   Curved OR Sharp',
'Match the four slots along the shell to the sloping tabs on the deck.',
'Lower the shell straight down over both doors. Move each door using its window.',
'No tools needed. Lift the shell to reload. Carry the train by supporting the base, never by the roof.')
step('feed','Thread the guideway','ADULT','First test   /   2 beams and 3 temporary strips, 296 mm each',
'Try a short offcut through each tunnel. It must slide freely. Clear burrs first.',
'Feed all three strips A/B/A UP into the first beam. Slide the second beam onto the free ends.',
'Work on a flat table. Hold both beams together and centre the strips. Keep an adult at the open ends.')
step('slide','Set up the short test','TEAM','Finished train   /   short test line',
'Use the Bench Test book. Weigh the car first. Adult mounts beams and one stop, then slides car on.',
'Check both hooks pass under the track edges. Adult secures the other stop before testing.',
'Do the float check on the next page. Stop if any magnet moves out of a tunnel or the train scrapes.')
step('pivot','Build two levers','ADULT','2 blocks   /   2 levers   /   2 long bolts, nuts, washers and short pins',
'Fit an M4 nut under each block. Put a washer under each long bolt head.',
'Pass the 35 mm bolt through the lever pivot into the nut. Use the 20 mm bolt as a loose lock pin.',
'Orient each block with two side sockets and one facing you. Recess the nut. Check free rotation and no protruding tip.')
step('station','Finish the station','ADULT','1 platform   /   2 gates   /   2 buffers   /   10 board screws',
'Mount the platform and both gates from below. Open the gates. Slide the train on.',
'Use buffer-left at the left end. Add both red stops last. Hold the car steady.',
'Two board screws per part. Both low wings must block all three tunnels. Never invert a loose train.')
step('gates','Stop and go','TEAM','Left picture   /   closed                     Right picture   /   open',
'Your helper lifts the short pin. Move the wide handle until the arm clears the track.',
'Your helper puts the pin in the new hole. To close, point the arm across the rails.',
'Always clear the train and fingers first. Turn each arm towards its nearest track end.')
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.lib.units import mm
import json,math
for n,f in [('B','trebucbd'),('R','trebuc'),('H','arialbd')]:pm.registerFont(TTFont(n,'C:/Windows/Fonts/'+f+'.ttf'))
c=canvas.Canvas(str(O/'Oliver-Express.pdf'),pagesize=(792,612))
c.setTitle('Oliver Express | Build a magnetic shuttle');c.setAuthor(credit)
ink='#102b46';blue='#125da3';teal='#007467';orange='#bf401d';pale='#eaf4fb';gold='#ffce4c';white='#ffffff'
marks=json.loads(Path('art/points.json').read_text())
def rect(x,y,w,h,col,r=0):
    c.setFillColor(HexColor(col));c.roundRect(x,y,w,h,r,fill=1,stroke=0)
def text(x,y,t,sz=14,col=ink,font='B',limit=740):
    if pm.stringWidth(t,font,sz)>limit:sz*=limit/pm.stringWidth(t,font,sz)
    c.setFillColor(HexColor(col));c.setFont(font,sz);c.drawString(x,y,t)
def para(x,y,t,w=690,sz=16,col=ink):
    for line in simpleSplit(t,'R',sz,w):
        text(x,y,line,sz,col,'R',w);y-=sz*1.26
    return y
def pic(name,x,y,w,h):
    c.drawImage(name,x,y,w,h,preserveAspectRatio=True,anchor='c')
def bar(label,title):
    c.bookmarkPage('p'+str(c.getPageNumber()));c.addOutlineEntry(title,'p'+str(c.getPageNumber()))
    rect(0,556,792,56,ink);text(34,576,'OLIVER  /  EXPRESS',15,white,'H')
    text(545,576,label.upper(),13,gold,'H',212)
    text(34,506,title,32,ink,'B',719)
def end():
    rect(33,33,725,1,'#c5d9e9');text(34,14,credit,11,blue);text(254,14,notice,10,ink,'R')
    text(724,14,'%02d'%c.getPageNumber(),12,ink,'H');c.showPage()
def cards(title,rows,label='Adult guide'):
    bar(label,title)
    dh=440/len(rows)
    for i,(h,t) in enumerate(rows):
        y=485-dh*(i+1)
        rect(34,y,724,dh-6,pale if i%2==0 else '#f3f7fa',12)
        text(51,y+dh-31,h,18,blue)
        last=para(51,y+dh-54,t,689,15)
        if last<y-9:print('check card',title,h,last-y)
    end()
def row(y,a,b,d=''):
    rect(34,y-9,724,32,pale if int(y)%2 else '#f3f7fa',5)
    text(44,y,a,13,ink,'B',167);text(221,y,b,13,ink,'R',424);text(656,y,d,13,blue,'B',95)
def arrow(x,y,a,b):
    d=math.hypot(a-x,b-y)
    if d<4:return
    c.saveState();c.translate(a,b);c.rotate(math.degrees(math.atan2(b-y,a-x)))
    c.setLineCap(1)
    for cl,sw in [(white,6),(orange,3)]:
        c.setStrokeColor(HexColor(cl));c.setLineWidth(sw);c.line(-d,0,-1,0)
        c.line(-7,3.6,0,0);c.line(-7,-3.6,0,0)
    c.restoreState()
def build(i):
    name,title,who,kit,a,b,tip=steps[i-1]
    c.bookmarkPage('p'+str(c.getPageNumber()));c.addOutlineEntry(str(i)+'  '+title,'p'+str(c.getPageNumber()))
    rect(0,536,792,76,ink);rect(26,549,54,50,gold,10)
    text(35,562,'%02d'%i,28,ink,'H');text(99,562,title,29,white,'B',492)
    rect(624,557,131,33,orange if who=='ADULT' else teal,9);text(644,568,who,14,white,'H')
    rect(34,487,724,36,pale,9);text(47,499,'GET',13,blue,'H');text(95,498,kit,15,ink,'B',645)
    w=476;h=w*940/1560;X=23;Y=152
    pic('art/'+name+'.png',X,Y,w,h)
    for aa,bb in marks[name]:
        arrow(X+aa[0]*w/1560,Y+aa[1]*w/1560,X+bb[0]*w/1560,Y+bb[1]*w/1560)
    for j,t in enumerate([a,b]):
        yy=444-152*j
        rect(513,yy-8,31,31,blue,9);text(524,yy+1,str(j+1),15,white,'H')
        last=para(515,yy-32,t,231,16.5)
        if last<yy-159:print('text',i,last-yy)
    rect(34,48,724,73,'#e5f7f1',10);text(50,80,'CHECK',15,teal,'H')
    para(132,88,tip,605,15)
    end()
rect(0,0,792,612,ink)
text(41,559,'BUILD BOOK     /     MAGNETIC RAILWAY                                    OLIVER’S ENGINEERING LAB',14,gold,'H')
text(37,480,'Oliver Express',66,white)
text(41,439,'Build it. Float it. Take four friends for a ride.',23,'#95ebd9')
rect(28,76,736,344,white,12)
plate(c,'hero',37,108,433)
plate(c,'stack',457,142,294,False)
text(514,100,'9 printed train pieces',16,teal)
text(40,15,credit,11,white);text(255,15,notice,10,white,'R')
text(39,39,'AGES 8+   WITH AN ADULT      /      CURVED + SHARP      /      ONE COLOUR      /      NO GLUE',14,white,'H')
c.showPage()
bar('Two ways to build','Which train will you build?')
for i,(file,title,cap) in enumerate([('../boarding','A    Curved','A smooth roof and rounded noses.'),('../sharp','B    Sharp','Faceted shoulders and sharp corners.')]):
    x=34+368*i
    pic(file+'.png',x,297,354,169);text(x,264,title,22,blue);text(x,236,cap,15)
rect(34,56,724,150,pale,12)
text(51,175,'Open Shared. Then choose just ONE other folder.',21,blue)
para(51,145,'Print everything on the checklist from Shared plus Curved OR Sharp. Only the one-piece shell changes. The deck, magnetic shoe, two doors and whole railway are shared. Both trains follow the same picture steps. The pictures show the curved train.',687,16)
text(51,75,'The colours help you find parts. Every plastic piece can be the same colour.',15,teal)
end()
cards('Oliver and the grown-up',[
('OLIVER    /    Find, match and test','Sort cool parts. Count the holes. Try the doors and seat the passengers. Blue and green show new pieces. Orange arrows show where to move them.'),
('TEAM    /    Work together','Oliver holds cool plastic parts. An adult handles all screws, cutters, magnets, gates and power tools. The short pin and little figures are choking hazards.'),
('ADULT    /    Control the magnets','Count every strip and scrap. Keep them away from mouths, younger children and pets. Stop if a part cracks. If someone might have swallowed a magnet, get medical help immediately.'),
('A prototype to test together','This model has digital fit checks, not a physical test. Try the short track before committing to a full build. The train needs a hand push. It does not drive itself.')],'Safety first')
bar('Canada   /   CAD','Shopping list for one railway')
items=[('One magnetic roll','CHUNNIAO 10 ft, 1/2 × 0.12 in, no adhesive [1]','$43.99*'),('One 1 kg spool','Bambu PLA Basic [2]  OR  Bambu PETG HF [3]','$22.99 / 29.99'),('Small screws','M2 × 6 mm stainless Phillips tapping screws, 4 used, pack of 100 [5]','$9.99'),('One flat board','1/2 in × 24 × 48 in panel [6], cut to 720 × 260 mm','$10.20'),('18 board screws','#6 × 3/4 in flat head, square drive [7], buy a pack','$8 est.'),('Two gate kits','Each kit below, including a lock pin [8]','$8 est. total'),('Cut and print','Store cut $5 and printer power $2, both estimates','$7 est.')]
for i,v in enumerate(items):row(457-35*i,*v)
text(36,212,'Gate kit details    /    Also buy 4 nylon M3 × 12 pan screws ($4 est. total, p. 29)',16,blue)
para(36,189,'1 pan-head M4 × 35 mm bolt, 1 M4 hex nut, 1 thin M4 washer and 1 M4 × 20 mm pan-head screw as a removable pin. Choose a 0.7 mm thread pitch. No glue or double-sided tape.',715,14)
rect(34,92,724,50,ink,8);text(49,111,'ESTIMATED TOTAL     PLA   $114.17                    PETG HF   $121.17',18,white,'H')
para(36,71,'*Canadian storefront amount treated as CAD. Confirm checkout, stock and prices. Before delivery, duty, tax and tools. Listing links are at the back. Checked 14 Dec 2026.',715,12)
end()
bar('Tools   /   CAD','What the grown-up needs')
tools=[('FDM printer','Bambu A1 mini example [9], 0.4 mm nozzle, 180 mm bed','$259'),('Printer setup','Computer with a compatible slicer, correct build plate','On hand'),('Drill kit','Drill, 4 mm bit, countersink, scrap backing and two clamps','$80 est.'),('Hand tools','Small Phillips, square bit, driver, 7 mm wrench, fine file','$20 est.'),('Measure','Calipers and kitchen scale with 1 g resolution','$35 est.'),('Mark and cut','Ruler, marker, scissors, paper, pencil, scrap card, soft cloth','$10 est.'),('Protection','Safety glasses for both builders','$15 est.'),('PETG HF only','Dedicated filament dryer capable of 65 °C [4]','$90 est.')]
for i,v in enumerate(tools):row(458-35*i,*v)
text(35,169,'If you need to buy the tools too',18,blue)
para(36,144,'Allow $444 for the printer and common tools or $534 with a dryer. Total project estimate with these tools is $558.17 for PLA or $655.17 for PETG HF. Assumes an existing computer and access to a paper printer for templates.',714,15)
text(36,57,'Includes $25 est. for M3 × 0.5 tap, holder, 2.5 and 3.3 mm bits. Use scrap wood, paper and bags of sand for tests.',14,teal)
end()
cards('Make the pieces',[
('One material for the entire print','Use 1.75 mm Bambu Lab PLA Basic or PETG HF. PLA Basic is the easier first build. For PETG HF, follow the spool instructions. Bambu specifies 65 °C for 8 hours in a blast dryer [4].'),
('Open one STL at a time','Use your printer and filament profiles. Import in mm at 100%. Keep the supplied rotations and drop each model to the bed. Shell height must read 174 mm. Never shrink it to fit.'),
('Tall parts need a firm start','Print the shell nose-down, beams and shoe on end, and the deck and doors flat. Add a 6–8 mm outer brim to tall parts. Use a clean plate. Slow the tall prints and check the first layers with an adult.'),
('Use one colour','Start with a 0.4 mm nozzle, 0.20 mm layers, 3 walls, 3 top and bottom layers and 10% infill. Preview the magnet tunnels. Print just two beams for the first test. Trim the brims after cooling.')])
for ix,parts in enumerate([list(bom)]):
    bar('Print checklist   /   '+str(ix+1),'Find the matching shapes')
    for i,k in enumerate(parts):
        x=34+i%5*146;y=345-i//5*139
        rect(x,y,140,131,pale,9);rect(x+4,y+33,132,94,white,6)
        pic('art/part-'+k+'.png',x+9,y+36,120,89)
        text(x+9,y+11,str(bom[k])+' ×  '+k,13,ink,'B',124)
    text(36,46,'26 prints. See page 29 before step 1. Use ONLY the new three-lane files and templates.',13,teal)
    end()
bar('Magnets   /   adult','Match the marked faces')
para(36,462,'Buy one CHUNNIAO 10 ft flexible maglev strip [1]. It is 12.7 mm wide and 3.048 mm thick. One face is north and the other south. Ordinary fridge tape may have alternating poles.',713,16)
for i,t in enumerate(['TRAIN PAD','TRACK STRIP']):
    y=337-i*73
    rect(50,y,290,37,ink,7);rect(50,y+(0 if not i else 23),290,14,gold,4)
    text(127,y+(19 if not i else 5),t,12,white,'H')
    for x in (70,180,299):text(x,y+(2 if not i else 25),'A',11)
arrow(95,333,95,305);arrow(300,307,300,334)
text(372,365,'Mark A on one face. B on the back.',18,blue)
para(372,338,'Check a sample. A over A should push away. B over B should too. The drawing shows an outside lane. Reverse BOTH strips in the centre lane.',367,15)
for i,v in enumerate([('2 × 132 + 1 × 70 mm','Car faces DOWN in this order. A outside, B centre, A outside.'),('3 × 296 mm','Temporary test rails. Top faces A / B / A.'),('3 × 596 mm','Full-length rails. Top faces A / B / A. Keep each rail continuous.')]):row(215-35*i,*v)
para(36,103,'Cut squarely and measure each piece. Use 3,010 mm total plus a 12 mm fit sample from the 3,048 mm roll. Channels are 13.4 mm wide × 3.4 mm deep. If the actual stock buckles or stands proud, stop. Never force the covers.',710,14)
end()
for n in range(1,8):build(n)
cards('Four corners, one test',[
('Keep the short line still','Follow the Bench Test book. Use the middle two board positions and secure both ends. Keep fingers clear of the approaching car. Never let the train run off the end.'),
('Measure the space under the shoe','Try thin paper shims at both ends of each strip. Aim for 1–2 mm. Allow 0.5–3.5 mm of free space, within 0.5 mm of each other, and at least 1 mm below the beam lip above both keepers. Record the mass and gaps.'),
('If one side drags','Remove the cargo, check that A meets A outside and B meets B in the middle, and check that all strips lie flat. Check each roller spins. Check for rubbing screws, rough seams and a twisted frame. Never add loose magnets.'),
('Stop if it will not float','See pages 27–28. Test all four riders and both empty baskets. If any corner rubs or falls below 0.5 mm, stop. The strip has no verified lift curve.')],'Adult test')
cards('Mark the baseboard',[
('Get a flat panel cut to 720 × 260 mm','Use 12–13 mm thickness. The next three pages are full-size marking strips. Print those pages on US Letter landscape at 100% or Actual Size. Check the 50 mm bar with a ruler.'),
('Work on the top face','Trim the three rectangles. Align A, B and C from left to right with the arrows facing the platform side. Align the bottom edge 50 mm above the front edge of the board. Widths are 230, 260 and 230 mm.'),
('Check the actual holes first','Place the printed parts over the marks. The track runs along the centre. Check each pair of mounting holes with its part before drilling. Adult clamps the board over scrap and wears eye protection.'),
('Make 18 clearance holes','Adult drills straight through the board with a 4 mm bit. Lightly countersink underneath. Drive the flat #6 screws from below into the printed pilot holes by hand. Seat flush. Check no tips emerge.')],'Adult only')
holes=[(x,11.5,'T') for x in (-270,-180,-120,-30,30,120,180,270)]+[(x,-57,'G') for x in (-279,-249,249,279)]+[(x,-69,'P') for x in (-222,-122)]+[(x,y,'B') for x in (-315,315) for y in (11,23)]
# Move the page joins away from pilot centres, preserving the same 720 mm span.
for i,(lo,hi) in enumerate([(-360,-130),(-130,130),(130,360)]):
    w=(hi-lo)*mm;xx=(792-w)/2;yy=79
    text(32,570,'DRILL TEMPLATE   /   '+ 'ABC'[i]+'    •    '+str(hi-lo)+' × 160 mm    •    PRINT AT 100%',15,ink,'H')
    text(32,546,'Cut on the frame. Only the crosshairs mark screw centres. Check the 50 mm bar.',13,blue)
    for j in range(3):
        rect(579+59*j,548,57,36,blue if i==j else pale,3)
        text(601+j*59,559,'ABC'[j],17,white if i==j else ink)
    def footprint(x,y,dx,dy,col):
        left=max(lo,x);right=min(hi,x+dx)
        if right>left:rect(xx+(left-lo)*mm,yy+(80+y)*mm,(right-left)*mm,dy*mm,col)
    footprint(-300,-32,600,64,'#ebf3fa')
    footprint(-237,-69,130,24,'#d8f4ee')
    for side in [-1,1]:
        footprint(side*264-25,-76,50,32,'#fff2cd')
        footprint(-325 if side<0 else 301,5,24,24,'#ffe3da')
    for seam in (-150,0,150):
        if lo<seam<hi:
            xx1=xx+(seam-lo)*mm
            rect(xx1-.6,yy+48*mm,1.2,64*mm,'#b2c7da')
    text(xx+12,yy+62*mm,'TRACK   /   align the beam edges with the blue band',11,blue)
    text(xx+14,yy+41*mm,'Shaded areas help place parts. Leave all unmarked paper clear.',11,teal)
    c.setStrokeColor(HexColor(ink));c.setLineWidth(.8);c.rect(xx,yy,w,160*mm)
    c.setStrokeColor(HexColor('#96abc0'));c.setDash(4,3);c.line(xx,yy+80*mm,xx+w,yy+80*mm);c.setDash()
    for x,y,k in holes:
        if lo<=x<hi:
            X=xx+(x-lo)*mm;Y=yy+(y+80)*mm
            c.setStrokeColor(HexColor(ink));c.circle(X,Y,2*mm);c.line(X-9,Y,X+9,Y);c.line(X,Y-9,X,Y+9)
            text(X-4,Y+12,k,10,blue)
    text(xx+15,yy+160*mm-32,'T  track      G  gate      P  platform      B  buffer',13,ink)
    c.setLineWidth(1.5);c.line(xx+35,yy+354,xx+35+50*mm,yy+354)
    for x in (xx+35,xx+35+50*mm):c.line(x,yy+348,x,yy+360)
    text(xx+78,yy+367,'50 mm',13)
    text(xx+w-112,yy+350,'ABC'[i],55,blue,'H')
    text(xx+w/2-85,yy+10,'FRONT   /   PLATFORM SIDE',10,teal,'H')

    text(35,50,['LEFT   /   7 holes. Join right edge to B.','MIDDLE   /   5 holes. Join A on the left and C on the right.','RIGHT   /   6 holes. Join left edge to B.'][i]+'    Keep this edge 50 mm from board front.',13)
    end()
cards('Connect all four beams',[
('Save the short strips','An adult removes the train and pulls the three 296 mm strips out of the test beams. Store them away from children. Check both new beams for burrs.'),
('Thread three 596 mm magnets','Feed the strips through the beams one at a time, outer A faces up and centre B face up. Keep them straight and level. Bring the four beams together. Leave 2 mm of empty tunnel at each end.'),
('Fix the beams to the board','Match the T marks. Keep the beam edges flush against a straightedge. Drive eight board screws up into the feet, two per beam. Do not drill through a magnet.'),
('The buffers close the tunnels','Leave an end open for the train until step 9. The low wings on both buffers must block all three tunnels before use. Keep the magnets supervised until the stops are secure.')])
for n in range(8,11):build(n)
cards('First trip to the station',[
('01     Check before each trip','Adult checks the screw heads, enclosed magnets, free-moving lever and both buffers. Stop if a part is loose, cracked or rubbing. Never play with loose magnets or small fasteners.'),
('02     All aboard','Set the left gate across the track. Slide the platform door using the window. Lift the whole shell to seat the people. Lower it over the doors and check the four tabs.'),
('03     Push and reverse','Close the doors. Give a gentle push to the right. The closed gate catches the nose. Push left to return. Open one gate to try the backup buffer, then move clear before closing it.'),
('04     Try an experiment','Measure the gap with two passengers, then four. Keep riders in opposite pairs. Which gap is bigger? Try the same loads in the simulator and compare your measurements.')],'Oliver + adult')
bar('Adult reference','Parts audit and sources')
text(36,467,'Fastener count   /   one complete railway',17,blue)
para(36,445,'4 M2 screws and 4 nylon axles in the train, 18 board screws and 2 gate kits. No loose roof, guide rails or track covers. Use self-tapping screws with 6 mm under the head. Check all screws are snug. The removable shell is gravity-seated. Support the underside when handling.',713,14)
for i,(label,url) in enumerate(sources):
    y=350-i*26
    text(38,y,'[%d]'%(i+1),13,ink)
    text(84,y,label,14,blue)
    c.linkURL(url,(78,y-4,756,y+16),relative=0)
text(36,51,'Click any blue source to open it. Allowances cover hardware where a reliable local price was unavailable.',12,teal)
end()
bar('Adult reference   /   15 Dec 2026','What the moving train weighs')
para(36,475,'Bambu Studio 2.0.1.50  /  A1 mini 0.4 mm  /  Textured PEI  /  Standard 0.20 mm. Three walls, three top and bottom layers, 10% infill. Brims and supports excluded. Four riders and two empty baskets ride along.',714,15)
for i,v in enumerate([
('Design','Printed train     +     magnets and screws     =     total','Air gap'),
('Curved · PLA Basic','158.11 g          +          48.5–53.7 g          =          206.7–211.8 g','2.10–2.24 mm'),
('Sharp · PLA Basic','156.52 g          +          48.5–53.7 g          =          205.1–210.2 g','2.14–2.29 mm'),
('Curved · PETG HF','154.12 g          +          48.5–53.7 g          =          202.7–207.8 g','2.21–2.35 mm'),
('Sharp · PETG HF','152.57 g          +          48.5–53.7 g          =          201.1–206.3 g','2.25–2.40 mm')]):row(397-i*37,*v)
text(36,206,'Where the range comes from',18,blue)
para(36,180,'The three moving strips occupy 12.93 cubic centimetres. Using 3.6–4.0 g per cubic centimetre for flexible ferrite gives 46.5–51.7 g. Allow 2 g for eight screws. Weigh these parts to replace both assumptions. Add any extra cargo separately.',710,15)
text(36,104,'Flexible ferrite density reference   /   Magtech Taiwan',13,blue)
c.linkURL('https://en.magtech.com.tw/products_detail/61',(35,99,460,120))
text(36,64,'Air gaps assume 160 mT and level loading. See the test on the next page before building the full line.',14,teal)
end()
cards('Will it float with everyone aboard?',[
('01    Test a prediction','The three lanes predict a 1.18 mm air gap at 250 g and 160 mT. At 140 mT the model touches down. The supplier gives no lift curve. Follow the separate Bench Test workbook to check the real strips.'),
('02    Check the print preview','All 32 slices ran without supports. The steepest outer slopes reach 45 degrees. Inspect shoe ramps and window tips. Check floating shell paths at 144.6 mm on Curved and 134 mm on Sharp. Add a 7 mm outer brim to tall parts and slice again.'),
('03    Test the real strips with an adult','Use the short track on page 16. Weigh the whole loaded car. Check all four gaps at the middle and across the joint. Keep each gap between 0.5 and 3.5 mm, with at most 0.5 mm difference. Check again after a push in both directions.'),
('04    Decide before printing more','If a hook touches, a corner drags or the train tips, stop. Check the magnet faces, level the beams and centre the load. Repeat with the full load. Only continue when the loaded car passes.')],'Adult reference   /   Lift test')
bar('Do this before step 1','Four little wheels keep us straight')
pic('art/axles.png',23,205,420,272)
text(448,453,'ADULT    /    Before magnets',17,blue)
para(448,424,'Clear the four outer tabs with a 2.5 mm bit. Tap straight through each with an M3 × 0.5 tap. Clear chips. Turn the shoe upside down.',305,15)
para(448,323,'Clear each roller hole to 3.3 mm. Only the tab gets threads. Pass the M3 × 12 nylon screw up through the roller. Set the gap on page 30.',305,15)
rect(35,65,722,143,pale,9)
para(51,182,'Spin all four. Heads stay below. Tips must stay inside the tabs. Mark the screw heads and tabs with matching lines. Stop if an axle loosens, turns or strips. Check before each run.',685,14)
para(51,132,'Start with 9 mm wheels for 0.25 mm per side. If tight after aligning, try roller-loose (8.7 mm). If it rattles, try roller-close (9.2 mm). Replace all four together. Check on bare track first.',685,14)
text(48,79,'Axle example   /   Essentra NSE-34812-M3-12 at DigiKey Canada   /   4 required',13,blue)
c.linkURL('https://www.digikey.ca/en/products/detail/essentra-components/NSE-34812-M3-12/3814304',(42,73,725,95))
end()
bar('Step 0   /   Adult fit check','Does each wheel spin freely?')
rect(35,170,339,307,white,12)
local(c,'bolt',37,188,336,272,191,319,17.5)
rect(219,221,84,3.5,gold)
text(50,400,'Tab',15,blue)
text(48,294,'Wheel',15,teal)
text(287,279,'Axle',15,ink)
text(46,200,'Head',15,blue)
for x,y,xx,yy in [(81,405,130,410),(97,300,149,300),(283,283,191,283),(85,205,178,206)]:
    c.setLineWidth(1);c.setStrokeColor(HexColor(ink));c.line(x,y,xx,yy)
text(65,161,'Section through the axle. Shading shows solid parts.',12,blue)
text(390,441,'1    Slide',20,blue)
para(390,416,'3.0 mm axle. 3.3 mm hole. The screw must slide through the wheel without turning.',353,16)
text(390,345,'2    Set the 0.20 mm gap',20,blue)
para(390,319,'Slip a 0.20 mm paper gauge (yellow) under the screw head. Turn until it just touches. Pull the paper out.',354,16)
text(390,245,'3    Spin',20,blue)
para(390,219,'The wheel turns. The screw stays still. If it sticks, clear burrs and check the gap again.',354,16)
rect(35,52,721,93,'#e5f7f1',10)
text(51,116,'Bare track test   /   before magnets',16,teal)
para(51,92,'Centre the shoe. Aim for 0.25 mm per side with 9 mm wheels. Push gently sideways. A wheel must touch first. Stop if the wall rubs, a screw turns or a wheel jams.',685,14)
end()
bar('Reference    /    Inside the train','Where do the parts meet?')
plate(c,'section',29,205,374)
section(c,'body',585,324,4.3)
text(68,183,'Cut through the front seats',17,blue)
text(465,167,'Look straight into the cut',17,blue)
rect(34,51,721,90,pale,10)
para(51,109,'Follow the white gap between the train and the beam. The two hooks wrap under the edges. The yellow and green pieces are the three magnet pairs.',680,16)
end()
bar('Reference    /    Mechanical gate','Why does the arm turn?')
plate(c,'gate3',29,222,371)
plate(c,'pivotcut',396,222,354)
text(69,181,'Lift the red pin to unlock.',17,blue)
text(447,181,'The bolt stays in the block.',17,blue)
rect(34,51,721,90,pale,10)
para(51,109,'Adult checks the washer under the head and the nut underneath. The arm must turn freely and lock in both positions. See engineering sheets OE-013 and OE-014.',680,16)
end()
c.save()
