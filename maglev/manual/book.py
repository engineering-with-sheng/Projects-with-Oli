from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from collections import OrderedDict
D=Path('..')
O=Path('../../robot-sim/public/oliver')
bom={'gauge':1,'track':4,'cap-end':2,'cap':2,'pad':4,'frame':1,'cabin':1,'keeper':2,'nose':2,'wall':2,'door':2,'door-mirror':2,'bezel':2,'windshield':2,'roof':1,'crate':2,'passenger':4,'platform':1,'pivot':2,'lever':2,'buffer':2}
assert set(bom)=={p.stem for p in D.glob('*.stl')}
print(sum(bom.values()))
checklist='Choose Shared plus either Curved or Sharp. Do not print both styles.\nStyle parts: frame, roof, nose, windshield and wall.\nOLIVER EXPRESS  |  Print in mm, 100%, one material, supports off.\nPrint gauge first. Check a 150 mm track and a 174 mm frame.\nUse the supplied rotations. Arrange as independent objects.\nAdult supervises tools and all magnets. See Oliver-Express.pdf.\n\n'+''.join(f'[ ]   {v} x {k}.stl\n' for k,v in bom.items())
(D/'PRINT.txt').write_text(checklist)
with ZipFile(O/'Oliver-STLs.zip','w',ZIP_DEFLATED) as z:
    for k in bom:
        folder='Curved' if (D/'sharp'/(k+'.stl')).exists() else 'Shared'
        z.write(D/(k+'.stl'),folder+'/'+k+'.stl')
        if folder=='Curved':z.write(D/'sharp'/(k+'.stl'),'Sharp/'+k+'.stl')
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
step('fit','Test the fit','ADULT','1 gauge   /   1 small screw   /   strip offcut',
'Try a short piece in the slot. It should slide in easily.',
'Turn one small screw into a round hole by hand. Stop when snug.',
'Reject a split or loose test. Check scale and hole fit before printing more.')
step('pad','Hide a magnet','ADULT','4 pad trays   /   4 short magnets, 48 mm each',
'Set a blue tray flat with the pocket up.',
'Put the marked A face DOWN against the thin floor. Repeat for all four.',
'The flat magnet must sit below the rim. A faces the track through the plastic.')
step('four','Line up the four trays','TEAM','1 frame   /   4 filled trays',
'Stack card into a block 128 × 63 mm and 20 mm tall. Centre two rows of trays on it.',
'Lower the frame over the trays. Let both long skirts hang beside the block.',
'View from below. Leave a 9 mm space between tray ends and 46 mm between row centres. Keep A down.')
step('seats','Lower the cabin','TEAM','1 cabin floor   /   frame supported on four filled trays',
'Let your helper hold the frame and trays. Put the seats on top.',
'Match all eight little ears to the holes below. Ask your helper to hold them.',
'The tray holes and seat tabs must line up. If they move, your helper can hold one tray at a time from below.')
step('wash','Lock in the magnets','ADULT','8 small screws   /   2 per tray',
'Start one screw in every ear. Each passes through the frame into a tray.',
'Tighten a little at a time. Check the four cases stay shut when you lift the car.',
'Stop if any tip shows, the floor bends, or a case opens. Never use a power driver.')
step('keepers','Add the safety lips','TEAM','2 keepers   /   6 small screws',
'Flip the frame over. Put one strip on each long skirt.',
'The wide edges point IN. Your helper fits three screws on each side.',
'These lips reach under the beam. Slide the bare track in from an end to check.')
step('noses','Match the two noses','OLIVER','2 rounded nose bases',
'Turn the car upright. The narrow ends point away from the seats.',
'Set the tall corners beside the cabin. Find the two holes in each nose floor.',
'The two ends are twins. Rotate the second nose half a turn.')
step('under','Fasten from below','ADULT','4 small screws   /   2 per nose',
'Hold both noses in place. Turn the car over on a soft surface.',
'Drive two screws up into each nose. Turn the car upright again.',
'Each nose should stay still when gently pressed. Keep the screw heads low.')
step('door','Make a sliding door','TEAM','1 wall   /   1 door   /   1 door-mirror   /   1 bezel',
'Lay the wall flat. Put the two yellow doors in the built-in rails.',
'Windows go up. Handles face you and meet in the middle. Add the green rim.',
'Move the doors before adding screws. The tabs on the rim match four holes.')
step('bezel','Try the handles','TEAM','4 small screws per wall   /   build 2 walls',
'Your helper starts four screws around the rim. Keep them just snug.',
'Slide the handles apart and together. Repeat on the other wall.',
'Use eight screws in total. If a door sticks, remove burrs and ease the screws.')
step('wall','Join the sides','TEAM','2 finished walls   /   8 small screws',
'Fit one wall between the noses. Handles face out. The stripes sit low.',
'Your helper puts two screws at each end of the wall. Repeat on the far side.',
'The screws go into the tall posts. The wall tops must sit level with the noses.')
step('glass','Finish the curves','TEAM','2 windshield panels   /   4 small screws',
'Match each wide edge to the tall end of a nose. The vents go near the tip.',
'Seat each panel on the slope. Your helper adds two screws at a right angle to it.',
'Both panels print flat. The outside faces the sky.')
step('cargo','Give everyone a seat','OLIVER','4 passengers   /   2 open crates',
'Put one round foot in each seat. Drop one basket into each end.',
'Keep both baskets empty for the first test. Count four riders and two crates.',
'Load both ends equally. To change baskets later, an adult takes off the roof.')
step('roof','Close the roof','TEAM','1 curved roof   /   4 small screws',
'Set the roof on the walls. Its detailed face faces up.',
'Your helper fits four screws. Open and close the doors. Weigh the car.',
'Use a hand driver. A roof that rocks means something underneath is out of place.')
step('short','Build a short test line','ADULT','2 tracks   /   2 cap-end   /   2 test strips, 296 mm   /   12 screws',
'Butt two tracks together. Lay both strips A up. Centre each strip 9 mm from a side.',
'Point the closed cap ends OUT. Lower the covers over the strips. Fit six screws per cap.',
'Keep both beams aligned on a flat surface. Use the close-up on the next page.')
step('test','Check the covers','ADULT','Close-up   /   6 small screws per cap',
'Start the middle pair. Add the two pairs near the ends. Turn gently by hand.',
'Check the seam is flat and no strip can escape. Both tracks must stay aligned.',
'The screw heads sit between the rails. Never drive through a magnet. Check no case rocks.')
step('slide','Does it float?','TEAM','Short line   /   finished car   /   paper shims',
'Hold both tracks together. Slide the car on from an end. The lips go under the beam.',
'Centre the train. Check for a gap at all four pads. Push softly and catch it.',
'Use the test on the next page. Stop if the car catches or the covers rub.')
step('long','Make the full line','ADULT','4 tracks   /   2 end caps   /   2 open caps   /   2 strips, 596 mm',
'After the board is ready, mount four bare tracks. Fit both long strips A up.',
'Blue closed ends face out. Green open caps go in the middle. Fit 24 small screws.',
'Start reused threads by turning backwards until they click. Replace stripped parts.')
step('pivot','Build two levers','ADULT','2 blocks   /   2 levers   /   2 long bolts, nuts, washers and short pins',
'Fit an M4 nut under each block. Put a washer under each long bolt head.',
'Pass the 35 mm bolt through the lever pivot into the nut. Use the 20 mm bolt as a loose lock pin.',
'Orient each block with two side sockets and one facing you. Recess the nut. Check free rotation and no protruding tip.')
step('station','Finish the station','ADULT','1 platform   /   2 gates   /   2 buffers   /   10 board screws',
'Mount the platform and both gates from below. Open the gates. Slide the train on.',
'Add the two red buffers LAST. Keep the train secure while working under the board.',
'Two board screws per part. The upright faces point towards the track. Never invert a loose train.')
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
c.setTitle('Oliver Express | Build a magnetic shuttle')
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
    rect(33,33,725,1,'#c5d9e9');text(34,14,'MAGLEV WORKSHOP     /     01     •     METRIC     •     ADULT SUPERVISION',10,blue)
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
pic('../boarding.png',27,76,738,348)
text(39,39,'AGES 8+   WITH AN ADULT      /      CURVED + SHARP      /      ONE COLOUR      /      NO GLUE',14,white,'H')
c.showPage()
bar('Two ways to build','Which train will you build?')
for i,(file,title,cap) in enumerate([('../boarding','A    Curved','A smooth roof and rounded noses.'),('../sharp','B    Sharp','Flat panels and crisp corners.')]):
    x=34+368*i
    pic(file+'.png',x,297,354,169);text(x,264,title,22,blue);text(x,236,cap,15)
rect(34,56,724,150,pale,12)
text(51,175,'Open Shared. Then choose just ONE other folder.',21,blue)
para(51,145,'Print everything on the checklist from Shared plus Curved OR Sharp. Keep the frame, walls, noses, roof and windshields together as a set. Both trains follow the same picture steps. The pictures show the curved train.',687,16)
text(51,75,'The colours help you find parts. Every plastic piece can be the same colour.',15,teal)
end()
cards('Oliver and the grown-up',[
('OLIVER    /    Find, match and test','Sort cool parts. Count the holes. Try the doors and seat the passengers. Blue and green show new pieces. Orange arrows show where to move them.'),
('TEAM    /    Work together','Oliver holds cool plastic parts. An adult handles all screws, cutters, magnets, gates and power tools. The short pin and little figures are choking hazards.'),
('ADULT    /    Control the magnets','Count every strip and scrap. Keep them away from mouths, younger children and pets. Stop if a cover cracks. If someone might have swallowed a magnet, get medical help immediately.'),
('A prototype to test together','This model has digital fit checks, not a physical test. Try the short track before committing to a full build. The train needs a hand push. It does not drive itself.')],'Safety first')
bar('Canada   /   CAD','Shopping list for one railway')
items=[('One magnetic roll','CHUNNIAO 10 ft, 1/2 × 0.12 in, no adhesive [1]','$43.99*'),('One 1 kg spool','Bambu PLA Basic [2]  OR  Bambu PETG HF [3]','$22.99 / 29.99'),('100 small screws','M2 × 6 mm stainless Phillips tapping screws, 66 used [5]','$9.99'),('One flat board','1/2 in × 24 × 48 in panel [6], cut to 720 × 260 mm','$10.20'),('18 board screws','#6 × 3/4 in flat head, square drive [7], buy a pack','$8 est.'),('Two gate kits','Each kit below, including a lock pin [8]','$8 est. total'),('Cut and print','Store cut $5 and printer power $2, both estimates','$7 est.')]
for i,v in enumerate(items):row(457-35*i,*v)
text(36,212,'Each gate kit',17,blue)
para(36,189,'1 pan-head M4 × 35 mm bolt, 1 M4 hex nut, 1 thin M4 washer and 1 M4 × 20 mm pan-head screw as a removable pin. Choose a 0.7 mm thread pitch. No glue or double-sided tape.',715,14)
rect(34,92,724,50,ink,8);text(49,111,'ESTIMATED TOTAL     PLA   $110.17                    PETG HF   $117.17',18,white,'H')
para(36,71,'*Canadian storefront amount treated as CAD. Confirm checkout, stock and prices. Before delivery, duty, tax and tools. Listing links are at the back. Checked 14 Dec 2026.',715,12)
end()
bar('Tools   /   CAD','What the grown-up needs')
tools=[('FDM printer','Bambu A1 mini example [9], 0.4 mm nozzle, 180 mm bed','$259'),('Printer setup','Computer with a compatible slicer, correct build plate','On hand'),('Drill kit','Drill, 4 mm bit, countersink, scrap backing and two clamps','$80 est.'),('Hand tools','Small Phillips, square bit, driver, 7 mm wrench, fine file','$20 est.'),('Measure','Calipers and kitchen scale with 1 g resolution','$35 est.'),('Mark and cut','Ruler, marker, scissors, paper, pencil, scrap card, soft cloth','$10 est.'),('Protection','Safety glasses for both builders','$15 est.'),('PETG HF only','Dedicated filament dryer capable of 65 °C [4]','$90 est.')]
for i,v in enumerate(tools):row(458-35*i,*v)
text(35,169,'If you need to buy the tools too',18,blue)
para(36,144,'Allow $419 for the printer and common tools or $509 with a dryer. Total project estimate with these tools is $529.17 for PLA or $626.17 for PETG HF. Assumes an existing computer and access to a paper printer for templates.',714,15)
text(36,57,'Already have the equipment? Use the shopping total on the previous page.',14,teal)
end()
cards('Make the pieces',[
('One material for the entire print','Use 1.75 mm Bambu Lab PLA Basic or PETG HF. PLA Basic is the easier first build. For PETG HF, follow the spool instructions. Bambu specifies 65 °C for 8 hours in a blast dryer [4].'),
('Open one STL at a time','Use your printer and filament profiles. Import in mm at 100%. Keep the supplied rotations and drop each model to the bed. Frame length must read 174 mm. Never shrink it to fit.'),
('Start with the gauge','Try a 0.4 mm nozzle, 0.20 mm layers, 3 walls, 3 top and bottom layers, 12% infill and supports off. Use 2 walls on the roof and windshields. Inspect the thin cap floors in the layer preview.'),
('Use the checklist','Run the fit check in step 1 before printing the rest. Check the slicer total against your spool. Print two beams and both end covers first. Save the two middle covers and last beams until the float test.')])
for ix,parts in enumerate([list(bom)[:11],list(bom)[11:]]):
    bar('Print checklist   /   '+str(ix+1),'Find the matching shapes')
    for i,k in enumerate(parts):
        x=33+i%4*183;y=345-i//4*139
        rect(x,y,174,131,pale,9);rect(x+4,y+33,166,94,white,6)
        pic('art/part-'+k+'.png',x+9,y+36,155,89)
        text(x+9,y+11,str(bom[k])+' ×  '+k,14,ink,'B',154)
    text(36,46,'Choose one style only. The gauge is for practice. The two end caps are reused on the full line.',13,teal)
    end()
bar('Magnets   /   adult','Match the marked faces')
para(36,462,'Buy one CHUNNIAO 10 ft flexible maglev strip [1]. It is 12.7 mm wide and 3.048 mm thick. One face is north and the other south. Ordinary fridge tape may have alternating poles.',713,16)
for i,t in enumerate(['TRAIN PAD','TRACK STRIP']):
    y=337-i*73
    rect(50,y,290,37,ink,7);rect(50,y+(0 if not i else 23),290,14,gold,4)
    text(127,y+(19 if not i else 5),t,12,white,'H')
    for x in (70,180,299):text(x,y+(2 if not i else 25),'A',11)
arrow(95,333,95,305);arrow(300,307,300,334)
text(372,365,'Mark A along one whole face.',18,blue)
para(372,338,'Cut one small sample. Hold it over the roll with A facing A. Feel a push? Good. If the faces stick, stop. Recheck the poles.',367,15)
for i,v in enumerate([('4 × 48 mm','Car magnets. Put A down against each tray floor.'),('2 × 296 mm','Temporary test rails. Put A up.'),('2 × 596 mm','Full-length rails. Put A up. Keep each rail continuous.')]):row(215-35*i,*v)
para(36,103,'Cut squarely and measure each piece. Use 1,976 mm total plus a short gauge sample from the 3,048 mm roll. Channels are 13.2 mm wide × 3.4 mm deep. If the actual stock buckles or stands proud, stop. Never force the covers.',710,14)
end()
for n in range(1,18):build(n)
cards('Four corners, one test',[
('Keep the short line still','An adult must hold both beams flush or temporarily mount them in the middle two board positions. Keep fingers clear of the approaching car. Never let the train run off the end.'),
('Measure the space under each case','Try thin paper shims at all four magnet pads. Aim for 1–3 mm of free space, within 0.5 mm of each other, and at least 1 mm below the beam lip above both keepers. Record the mass and gaps.'),
('If one side drags','Remove the cargo, check that A faces A, and check that all strips lie flat. Compare the four pad lengths. Check for rubbing screws, rough seams and a twisted frame. Never add loose magnets.'),
('Stop if it will not float','A 150 g train at an assumed 160 mT gives about 1.6 mm in the ideal model. The vendor does not provide a lift curve. If it stays on the covers or keepers, stop and check the magnet grade before continuing.')],'Adult test')
cards('Mark the baseboard',[
('Get a flat panel cut to 720 × 260 mm','Use 12–13 mm thickness. The next three pages are full-size marking strips. Print those pages on US Letter landscape at 100% or Actual Size. Check the 50 mm bar with a ruler.'),
('Work on the top face','Trim the three rectangles. Align A, B and C from left to right with the arrows facing the platform side. Align the bottom edge 50 mm above the front edge of the board. Widths are 230, 260 and 230 mm.'),
('Check the actual holes first','Place the printed parts over the marks. The track runs along the centre. Check each pair of mounting holes with its part before drilling. Adult clamps the board over scrap and wears eye protection.'),
('Make 18 clearance holes','Adult drills straight through the board with a 4 mm bit. Lightly countersink underneath. Drive the flat #6 screws from below into the printed pilot holes by hand. Seat flush. Check no tips emerge.')],'Adult only')
holes=[(x,0,'T') for x in (-270,-180,-120,-30,30,120,180,270)]+[(x,-52,'G') for x in (-279,-249,249,279)]+[(x,-63,'P') for x in (-222,-122)]+[(x,y,'B') for x in (-315,315) for y in (11,23)]
# Move the page joins away from pilot centres, preserving the same 720 mm span.
for i,(lo,hi) in enumerate([(-360,-130),(-130,130),(130,360)]):
    w=(hi-lo)*mm;xx=(792-w)/2;yy=79
    text(33,566,'BOARD    /    '+ 'ABC'[i]+'      •      '+str(hi-lo)+' × 160 mm      •      100% SIZE',16,ink,'H')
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
    text(xx+w/2-88,yy+14,'FRONT   /   PLATFORM SIDE',12,teal,'H')
    arrow(xx+w/2+95,yy+30,xx+w/2+95,yy+7)
    text(35,50,'Trim the rectangle. Place this edge 50 mm from the front edge of the board.',13)
    end()
cards('Swap the test rails',[
('Unload the train','An adult slides the car off the short line and takes out the 12 cap screws. Save them. Remove both 296 mm strips and put them away with the offcuts.'),
('Line up four tracks','Set all beams wide side up, touching end to end. Use a straightedge on the flange. Install eight board screws from underneath using the T marks. Check the seams with a fingertip.'),
('Get the two long strips','Lay both 596 mm strips across all four pieces. Centre them along the track. Leave 2 mm at each end. Both marked faces point up. The two rail centres are 46 mm apart.'),
('Sort the four covers','The two covers with end walls belong at the outside ends. Turn their closed ends away from each other. The other two covers are open at both ends.')])
for n in range(18,22):build(n)
cards('First trip to the station',[
('01     Check before each trip','Adult checks the screw heads, enclosed magnets, free-moving lever and both buffers. Stop if a part is loose, cracked or rubbing. Never play with loose magnets or small fasteners.'),
('02     All aboard','Set the left gate across the track. Slide both doors apart at the platform. Pass the little people through the doors. An adult can lift the roof by removing its four screws for easy access.'),
('03     Push and reverse','Close the doors. Give a gentle push to the right. The closed gate catches the nose. Push left to return. Open one gate to try the backup buffer, then move clear before closing it.'),
('04     Try an experiment','Measure the gap with two passengers, then four. Keep riders in opposite pairs. Which gap is bigger? Try the same loads in the simulator and compare your measurements.')],'Oliver + adult')
bar('Adult reference','Parts audit and sources')
text(36,467,'Small screws   /   66 installed',17,blue)
para(36,445,'8 cabin and pad trays  •  6 keepers  •  4 noses  •  8 door rims  •  8 walls  •  4 windshields  •  4 roof  •  24 track caps. Reuse 12 from the short test. Board screws are separate. Confirm self-tapping threads, 6 mm under the head, head diameter at most 4 mm and height at most 1.8 mm.',713,14)
for i,(label,url) in enumerate(sources):
    y=350-i*26
    text(38,y,'[%d]'%(i+1),13,ink)
    text(84,y,label,14,blue)
    c.linkURL(url,(78,y-4,756,y+16),relative=0)
text(36,51,'Click any blue source to open it. Allowances cover hardware where a reliable local price was unavailable.',12,teal)
end()
c.save()
