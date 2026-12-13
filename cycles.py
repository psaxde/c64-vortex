from py65.devices.mpu6502 import MPU
from pathlib import Path
for name in ['psaxde','vortex-run']:
 d=Path(name+'.prg').read_bytes()[2:]
 cpu=MPU(pc=2064);m=cpu.memory;m[2049:2049+len(d)]=d
 wait=2049+d.index(bytes([173,18,208,201,249]))
 m[0xd012]=249
 def run():
  start=cpu.processorCycles
  cpu.step()
  while cpu.pc!=wait:
   assert cpu.pc and cpu.processorCycles-start<50000,hex(cpu.pc)
   cpu.step()
  return cpu.processorCycles-start
 run()
 for part in range(12 if name=='psaxde' else 1):
  times=[]
  for t in range(512):
   m[0xdc00]=239 if t==1 else 255
   times.append(run())
  print(name,part,max(times),times.index(max(times)),m[253],m[224],flush=True)
