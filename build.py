import math,random,base64
from pathlib import Path
random.seed(64)
m=bytearray(65536)
def put(a,v):m[a:a+len(v)]=bytes(v)
def word(a):return [a&255,a>>8]
def pixel(x,y,c,force=True):
 if 0<=x<320 and 0<=y<200:
  i=y//8*40+x//8
  if force or not m[0x4000+i]:m[0x4000+i]=c*16
  m[8192+i*8+y%8]|=128>>(x%8)
for _ in range(220):
 x=random.randrange(320);y=random.randrange(133)
 pixel(x,y,random.choice([6,14,12,1,3]))
def sparkle(x,y):
 for i in range(-5,6):
  pixel(x+i,y,1);pixel(x,y+i,1)
 for i in [-1,1]:
  pixel(x+i,y-1,1);pixel(x+i,y+1,1)
for p in [(19,32),(290,66),(79,89),(260,11),(234,98),(41,112)]:sparkle(*p)
# Chrome lettering
def letter(k,x,y):
 if not(0<=x<40 and 0<=y<56):return False
 edge=min(x,39-x)+min(y,55-y)
 if k=='P':return x<10 or (y<33 and 39-x+min(y,32-y)>=6 and (y<10 or y>=23 or x>=30))
 if k=='S':return edge>=5 and (y<10 or y>=46 or 23<=y<33 or (x<10 if y<23 else x>=30))
 if k=='A':return min(x,39-x)+y>=8 and (x<10 or x>=30 or y<10 or 25<=y<35)
 if k=='X':return min(abs(x-y*.55-4),abs(x+y*.55-35))<6
 if k=='D':return 39-x+min(y,55-y)>=9 and (x<10 or x>=30 or y<10 or y>=46)
 return x<10 or y<10 or y>=46 or (23<=y<33 and x<34)
for j,k in enumerate('PSAXDE'):
 for y in range(64):
  for x in range(47):
   X=14+j*48+x+(56-y)//4;Y=y+16
   if letter(k,x,y):
    if y not in [14,29,30,31,43,51,54] or x<2:pixel(X,Y,[14,3,1,14,4,10,7][y//8])
   elif any(letter(k,x-i,y-i) for i in range(2,8)) and (x+y)%2:pixel(X,Y,6,False)
for p in [(57,16),(152,26),(185,68),(270,20)]:sparkle(*p)
for y in range(80,144):
 for x in range(320):
  if (x-160)**2+(y-121)**2<41**2 and (y<103 or y%8>=(y-96)//12+1):pixel(x,y,[7,7,7,8,8,10,2,4][y//8-10])
for x in range(320):
 h=int(136-abs(x-160)*.19+7*math.sin(x*.076)+4*math.sin(x*.17)+random.random()*3)
 for y in range(h,144):
  i=y//8*40+x//8
  m[8192+i*8+y%8]&=255^(128>>(x%8))
  if y==h or (y<h+10 and random.random()<.28 and x%3):pixel(x,y,14 if y==h else 6,False)
for y in range(144,168):
 for x in range(320):
  if y in [144,147,153,164] or any(int(160+i*(y-135)*.86)==x for i in range(-21,22)):pixel(x,y,4 if y<152 else 14)
for y in [171,172,196,197]:
 for x in range(320):pixel(x,y,6)
for i in range(40):m[0x4000+880+i]=0x30;m[0x4000+920+i]=0x10
# 24x21 sprites with shaded bands
for y in range(21):
 for x in range(24):
  r=math.hypot(x-11,y-10)
  if r<=10 and (r>9 or (x-8)**2+(y-6)**2<6 or (y not in (9,10) and (r<7 or (x+y)%2) and y>2 and y<17)):
   m[0x3fc0+y*3+x//8]|=128>>(x%8)
font='0e11111f111111 1e11111e11111e 0f10101010100f 1e11111111111e 1f10101e10101f 1f10101e101010 0f10101711110f 1111111f111111 0e04040404040e 0702020212120c 11121418141211 1010101010101f 111b1515111111 11191513111111 0e11111111110e 1e11111e101010 0e11111115120d 1e11111e141211 0f10100e01011e 1f040404040404 1111111111110e 11111111110a04 11111115151b11 11110a040a1111 11110a04040404 1f01020408101f 00000000000000 04040404040004 00000000000404 00040e1f0e0400 0e10101e11110e 02060a121f0202'.split()
msg='PSAXDE   *   PRESS PLAY!   *   INTO THE VORTEX   ...   A LITTLE LOVE LETTER TO THE COMMODORE 64   *   THREE VOICES ... EIGHT SPRITES ... AND A WHOLE LOT OF RASTER TIME!   *   GREETINGS TO ALL THE NIGHT OWLS STILL CODING AT DAWN   ...   '
msg=msg.ljust(256)
for i,c in enumerate(msg):
 for y,v in enumerate(bytes.fromhex(font['ABCDEFGHIJKLMNOPQRSTUVWXYZ !.*64'.index(c)])):
  for d in range(2):m[0x6000+(y*2+d)*256+i]=v*4
# Tracker: 768 sixteenths, three packed note/instrument lanes.
for n in range(256):
 f=int(440*2**((n%60+24-69)/12)*16777216/985248)
 m[0x7900+n]=f&255;m[0x7a00+n]=f>>8
 m[0x7b00+n]=[33,65,17,129,17][n//60]
for t in range(768):
 part=t//64;bar=t//16%4;q=t%16
 root=[[36,32,39,34],[33,36,29,31],[38,34,41,36],[31,34,29,36],[36,39,41,34],[33,31,29,28]][part%6][bar]
 scale=[0,2,3,5,7,8,10,12,14,15,17,19]
 motif=['0476431246742341','0024046700246749','7654321023456742','4702470267029702','0246797642104246','7744220077446699'][part%6]
 pitch=scale[int(motif[(q+bar*(part%3))%16])]
 bass=root-24+[0,12,0,7,0,0,12,7][(q+part)%8]+60*(part%2)
 lead=root+19+pitch-24+60*([2,1,0,1,2,0][part%6])
 arp=root-12+[0,3,7,12,15,12,7,3][(q+bar)%8]+60*((part+1)%3)
 if part not in [0,4,8] and q%4==0:arp=196 if q%8 else 120
 if part in [2,5,7,10,11] and q%4==2:arp=220
 if part>=6 and q%3:lead+=7
 for v,n in enumerate([bass,lead,arp]):m[0x7000+v*768+t]=n
# Project rotating solids into horizontal spans. Four boundaries per scanline.
from itertools import product
for frame in range(64):
 cube=frame<32
 points=list(product([-1,1],repeat=3)) if cube else [(0,1.65,0),(0,-1.65,0),(1.6,0,0),(-1.6,0,0),(0,0,1.6),(0,0,-1.6)]
 a=frame*math.pi/16;b=.46+.36*math.sin(2*a)
 screen=[]
 for x,y,z in points:
  x,z=x*math.cos(a)-z*math.sin(a),z*math.cos(a)+x*math.sin(a)
  y,z=y*math.cos(b)-z*math.sin(b),z*math.cos(b)+y*math.sin(b)
  screen.append((20+x*35/(6+z),10+y*35/(6+z),z))
 for row in range(20):
  hits=[]
  for i,(x,y,z) in enumerate(screen):
   for j,(u,v,w) in enumerate(screen[:i]):
    if sum(p!=q for p,q in zip(points[i],points[j]))!=(1 if cube else 2):continue
    if (y<=row+.5<v or v<=row+.5<y):
     k=(row+.5-y)/(v-y);hits.append((round(x+(u-x)*k),z+(w-z)*k))
  hits.sort()
  if not hits:edges=[20]*4
  else:
   inner=sorted(hits[1:-1],key=lambda h:h[1])
   edges=sorted([hits[0][0],hits[-1][0]]+[x for x,z in inner[:2] if z<.6])
   while len(edges)<4:edges.insert(-1,edges[-1])
  for i,x in enumerate(edges):m[0x8000+(row*4+i)*64+frame]=x
for i in range(256):
 x=int(172+136*math.sin(i*math.pi/128))
 m[0x4100+0x300+i]=x&255;m[0x4500+i]=int(176+19*math.sin(i*math.pi/64));m[0x4600+i]=x>>8
put(2049,[11,8,10,0,158,*b'2064',0,0,0])
pc=2064
def emit(*v):
 global pc
 put(pc,v);pc+=len(v)
def op(o,a):emit(o,*word(a))
def setreg(a,v):emit(169,v);op(141,a)
emit(120,216)
setreg(0xd011,11);setreg(0xd020,0);setreg(0xd021,0);setreg(0xd018,24)
emit(162,0);copy=pc
for i in range(4):op(189,0x4000+i*256);op(157,1024+i*256)
emit(232,208,(copy-pc-3)&255)
for i,c in enumerate([6,14,3,1,7,8,10,4]):
 setreg(2040+i,255);setreg(0xd027+i,c)
setreg(0xd015,255)
for i in range(25):setreg(0xd400+i,0)
for i in range(3):
 for r,v in [(3,6+i*2),(5,8),(6,0xc3)]:setreg(0xd400+i*7+r,v)
setreg(0xd418,12);setreg(0xd011,59)
for a in [251,252,253]:setreg(a,0)
wait=pc
op(173,0xd012);emit(201,249,208,249)
# Select one of three 256-step score pages.
op(173,251);emit(74,74,74);op(141,249)
op(173,253);emit(41,7,10,10,10,10,10,24);op(109,249);emit(168)
op(173,253);emit(74,74,74,170)
for i in range(3):
 op(189,0x7c00+3*i);op(141,pc+5)
 op(185,0x7000);emit(170)
 for j,r in enumerate([0,1,4]):
  op(189,0x7900+j*256);op(141,0xd400+i*7+r)
 op(173,253);emit(74,74,74,170)
 put(0x7c00+i*3,[112+i*3+k for k in range(3)])
# Pulse width modulation
op(173,251);emit(41,31,74,74,24,105,4);op(141,0xd409)
frame=pc
op(173,253);emit(41,3,170)
offsets=[]
for i in reversed(range(8)):
 op(189,0x5e00+i*4);op(141,0);offsets.append(pc-2)
emit(169,0)
for i in reversed(range(8)):
 op(174,251)
 # preserve accumulated mask via zero page
 op(141,254);emit(138,24,105,i*7,170)
 put(offsets[7-i],word(pc-2))
 op(189,0x4400);op(141,0xd000+i*2);op(189,0x4500);op(141,0xd001+i*2)
 op(189,0x4600);emit(74);op(173,254);emit(42)
op(141,0xd010)
# Refresh a quarter of the field per tick on scene changes.
op(173,251);emit(201,4,176,3);op(76,0x0d00)
dispatch=pc
# Dispatch through a page-indexed jump table.
op(174,253)
for i in range(2):
 op(189,0x7c20+i*32);op(141,pc+10-5*i)
op(76,0)
title=pc
op(173,251);emit(208,32,162,0)
for i in [0,256,512,624]:op(189,0x4000+i);op(157,1024+i)
emit(232,208,229);op(76,pc+13)
op(173,253);emit(201,22,144,3);op(76,0x9400)
resume=pc
# shift one pixels each frame, hidden rightmost character
for _ in range(1):
 emit(162,7);loop=pc
 for row in [22,23]:
  emit(24)
  for col in reversed(range(40)):op(62,8192+row*320+col*8)
 emit(202,48,3);op(76,loop)
op(173,251);emit(41,7,208,3);op(76,0)
insert=pc-2
op(76,0x7d00)
put(insert,word(pc));op(174,252)
for i in range(16):
 op(189,0x6800+256*(i//2));op(141,8192+22*320+312+i%8+i//8*320)
op(238,252);op(76,0x7d00)
assert pc<4096,hex(pc)
pc=0x7d00
op(238,251);emit(208,15);op(238,253);op(173,253);emit(201,24,208,5);setreg(253,0)
op(76,wait)
# Symmetric fields, each cell looks up a moving colour from a phase-shifted ramp
for i in range(8):put(0x5e00+i*4,[i*7,i*32,i*23,i*4])
for scene,start,table,ramp in [
 (1,0x4700,0x5a00,[0,0,6,6,14,3,1,3,14,6,0,0,0,0,0,0]),
 (2,0x1000,0x5c00,[0,6,4,10,8,7,1,7,10,4,6,0,0,0,0,0])]:
 pc=start
 for i in range(320):
  col=ramp[(i//4)%16] if 24<=i<296 else 0
  m[table+i]=17*col
 op(174,251)
 for y in range(11):
  for x in range(40):
   u=x-19.5;v=y-10.5
   r=math.hypot(u,v)
   phase=(int(-380/(r+1)+math.atan2(v,u)*21) if scene==1 else int(20*math.sin(u*.32+v*.45)+20*math.cos(r*.58)+v*4))%64
   op(189,table+phase)
   for row in [y,21-y]:op(141,1024+row*40+x)
 op(76,resume)
 assert pc< (0x6000 if scene==1 else 0x2000)
# Finale: diagonal colour cycling in the chrome lettering
pc=0x9400
for i in range(320):m[0x5800+i]=16*[6,14,3,1,7,8,10,4][i//8%8]
op(174,251)
for y in range(2,10):
 for x in range(40):
  op(189,0x5800+(x+6*y)%64);op(141,1024+y*40+x)
op(76,resume)
assert pc<0x9c00
pc=0x9c00
solid=pc
op(174,253)
for j in range(3):op(189,0x7c80+j*32);op(141,245+j)
emit(169,0,162,43);clear=pc
for i in range(20):op(157,1024+44*i)
emit(202,224,255,208,(clear-pc-5)&255)
for i in range(36):
 setreg(1024+random.randrange(880),random.choice([0x66,0xbb,0xcc]))
op(173,251);emit(74,74,41,31);op(141,249)
op(174,253);op(189,0x7c60);emit(24);op(109,249);emit(170)
# Shared span routine is generated below in free memory.
op(76,0x6000)
# Replace unrolled font columns with an 8-row font, reuse upper 2 KB.
fontdata=m[0x6000:0x7000]
for i in range(8):m[0x6800+i*256:0x6900+i*256]=fontdata[i*512:i*512+256]
pc=0x6000
for row in range(20):
 base=0x8000+row*256
 op(188,base)
 for j,col in enumerate([0x33,0xee,0x66]):
  emit(152);op(221,base+64*(j+1));emit(176,8,165,245+j);op(153,1064+row*40);emit(200,144,242)
op(76,resume)
assert pc<0x6800
scenes=[title,0x4700,solid,0x1000,solid,0x4700,0x1000,solid,0x4700,solid,0x1000,title]
for page in range(24):
 dest=scenes[page//2]
 m[0x7c20+page],m[0x7c40+page]=word(dest)
 m[0x7c60+page]=32 if page//2 in (4,7) else 0
 for j,col in enumerate([(3,14,6),(7,8,2),(1,10,4),(13,5,6)][(2,4,7,9).index(page//2) if dest==solid else 0]):
  m[0x7c80+j*32+page]=17*col
# Build six distinct depth/phase maps. Patch only the address low byte.
blocks=[0x0e00,0x6400,0x6600,0x7e00,0x9e00,0x5e40]
for idx,part in enumerate([1,3,5,6,8,10]):
 for page in [part*2,part*2+1]:
  for j,b in enumerate(word(blocks[idx])):m[0x7d20+j*32+page]=b
  for j,b in enumerate(word(scenes[part]+4)):m[0x7d60+j*32+page]=b
 for i in range(440):
  x=i%40-19.5;y=i//40-10.5
  r=math.hypot(x,y);t=math.atan2(y,x)
  m[blocks[idx]+i]=int([-380/(r+1)+t*21,20*math.sin(x*.32+y*.45)+20*math.cos(r*.58)+y*4,
    360/(abs(y)+1)+x*3,32*math.sin(x*.26)*math.cos(y*.45),r*7+20*math.cos(t*6),abs(x)*4+abs(y)*6][idx])%64
pc=0x0d00
op(174,253);op(189,0x7d80);emit(208,3);op(76,dispatch)
op(173,251);emit(208,24)
for j in range(4):op(189,0x7d20+j*32);op(141,240+j)
emit(160,0,162,110);loop=pc
emit(177,240,145,242,230,240,208,2,230,241,24,165,242,105,9,133,242,144,2,230,243,202,208,(loop-pc-24)&255)
op(76,dispatch)
assert pc<0xe00
pc=0x9fc0
data=bytes([1,8])+m[2049:pc]
Path('psaxde.prg').write_bytes(data)
Path('index.html').write_text(Path('player.html').read_text().replace('PROGRAM',base64.b64encode(data).decode()))

# Vortex Run shares the music engine and bitmap setup, then takes over at frame.
put(frame,[76,0,16])
m[8192:0x4400]=bytes(0x2400)
def glyph(ch):
 return bytes.fromhex(font['ABCDEFGHIJKLMNOPQRSTUVWXYZ !.*64'.index(ch)])+bytes(1)
def line(row,text,color):
 for i,ch in enumerate(text):
  cell=row*40+(40-len(text))//2+i
  put(8192+cell*8,glyph(ch));m[0x4000+cell]=color*16
line(1,'P S A X D E   *   V O R T E X   R U N',3)
line(2,'HULL                 CRYSTALS',14)
for i in range(3):put(8192+(3*40+6+i)*8,glyph('*'))
for i in range(16):put(8192+(3*40+18+i)*8,glyph('*'))
for j in range(6):
 for yy in range(40,199):
  for xx in [0,1]:pixel(32+j*44+xx,yy,14 if j in (0,5) else 6)
for i in range(135):
 xx=random.randrange(320);yy=random.randrange(40,200)
 if abs((xx-32)%44-22)<16:pixel(xx,yy,12,False)
for i in range(16):
 for yy in range(40,200):
  for xx in [31-i*2,253+i*2]:
   if (yy+i)%10<2:pixel(xx,yy,4 if i%4 else 6)
for j in range(3):
 for yy in range(21):
  for xx in range(24):
   d=abs(xx-11.5);h=abs(yy-10)
   on=[d<=yy*.56 and (d<2 or yy<16 or d>6) and (d<3 or d>yy*.34),
       d+h<10 and (d+h>7 or d<1 or h<1),
       (6<math.hypot(d,h)<9 or d+h<4 or abs(d-h)<1.2 and d<8)][j]
   if on:m[0x3f40+j*64+yy*3+xx//8]|=128>>(xx%8)
for i in range(256):
 lane=random.randrange(5)
 for j in range(3):m[0x4800+j*256+i]=lane;lane=(lane+2)%5
put(0x4b00,[66,110,154,198,242])
for i,msg in enumerate(['FIRE TO START','HULL LOST!  FIRE TO RETRY','YOU WIN!  FIRE TO REPLAY','']):
 put(0x5000+256*i,b''.join(glyph(ch) for ch in msg.center(32)))
# State, lives, crystals, lane, height, pattern, cooldown, fire latch
state,lives,score,lane,height,pattern,cool,latch=range(224,232)
pc=0x1000
labels={};fix=[]
def label(name):labels[name]=pc
def jump(name,branch=None):
 if branch is not None:emit(branch,3)
 fix.append((pc+1,name));op(76,0)
def load(a):op(173,a)
def save(a):op(141,a)
def test(a,mask):load(a);emit(41,mask)
# First entry only
load(232);emit(201,0xa5);jump('tick',208)
for a,v in [(232,165),(state,0),(latch,0),(lives,3),(score,0),(0xd010,0),(0xd001,211)]:
 setreg(a,v)
for i in range(4):
 setreg(2040+i,[253,254,255,255][i]);setreg(0xd027+i,[1,3,10,10][i])
label('tick')
load(state);emit(201,3);jump('running',208)
setreg(0xd015,0)
test(0xdc00,16);jump('fire',208)
setreg(latch,0);jump('display')
label('fire')
load(latch);jump('display',240)
for a,v in [(state,3),(lives,3),(score,0),(lane,2),(height,85),(cool,0),(latch,1),(0xd015,15)]:setreg(a,v)
load(251);save(pattern)
label('running')
load(cool);jump('move',208);op(206,cool);jump('fall')
label('move')
test(0xdc00,4);jump('right',240)
load(lane);jump('fall',208);op(206,lane);jump('delay')
label('right')
test(0xdc00,8);jump('fall',240)
load(lane);emit(201,4);jump('fall',208);op(238,lane)
label('delay');setreg(cool,6)
label('fall')
op(238,height);op(238,height)
load(score);emit(201,6);jump('position',176);op(238,height)
load(score);emit(201,12);jump('position',176);op(238,height)
label('position')
op(174,lane);op(189,0x4b00);save(0xd000)
for i in range(3):
 op(174,pattern);op(189,0x4800+i*256);emit(170);op(189,0x4b00);save(0xd002+2*i)
 load(height);save(0xd003+2*i)
load(height);emit(201,209);jump('display',176)
setreg(height,85);op(238,pattern)
load(0xd000)
for i in range(3):
 op(205,0xd002+2*i);jump('gain' if i==0 else 'hit',208)
jump('display')
label('gain');op(238,score);load(score);emit(201,16);jump('display',240);setreg(state,2);jump('display')
label('hit');op(206,lives);jump('display',240);setreg(state,1)
label('display')
for a,start,count,col in [(lives,1150,3,10),(score,1162,16,3)]:
 for i in range(count):
  load(a);emit(201,i+1,169,96,144,2,169,col*16);save(start+i)
load(state);emit(24,105,80);save(pc+7);emit(162,0);op(189,0x5000);op(157,8192+12*320+32);emit(232,208,247)
for i in range(32):setreg(1024+12*40+4+i,0x70)
op(76,0x7d00)
for a,name in fix:put(a,word(labels[name]))
assert pc<8192
# Set first-entry marker before jumping into the shared wait loop.
put(frame,[76,0,16])
# Initialise the marker before the first frame from BASIC.
put(2064,[76,0,30])
pc=0x1e00
emit(120,216);setreg(232,0);emit(169,11);op(76,2068)
game=bytes([1,8])+m[2049:0x7e00]
Path('vortex-run.prg').write_bytes(game)
Path('game.html').write_text(Path('player.html').read_text().replace('PROGRAM',base64.b64encode(game).decode()).replace('const game=false','const game=true').replace('psaxde.prg','vortex-run.prg').replace('PSAXDE.PRG','GAME.PRG').replace('PSAXDE • Raster Club','Vortex Run • PSAXDE'))
