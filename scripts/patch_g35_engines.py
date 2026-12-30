from pathlib import Path

# Build trigger: run the G35 engine patch after the workflow is installed.

p = Path("index.html")
s = p.read_text(encoding="utf-8")

# The G35 is lazily created by LZ(), but it must also be switched on/off
# with the other vehicle groups after the selected vehicle has been built.
old_visibility = "CP.mus.visible=B.veh===4;{const SM_="
new_visibility = "CP.mus.visible=B.veh===4;CP.g35c.visible=B.veh===15;{const SM_="
if old_visibility in s:
    s = s.replace(old_visibility, new_visibility, 1)
    p.write_text(s, encoding="utf-8")
    print("Added G35 selected-vehicle visibility switch.")
elif new_visibility in s:
    print("G35 selected-vehicle visibility switch already present.")
else:
    raise SystemExit("Expected vehicle visibility block not found; refusing to patch.")

old = """  if(k===5){
    const N=[[0,90],[900,145],[1800,220],[2800,270],[3800,285],[4800,286],[5600,278],[6200,260],[6800,225],[7200,170],[7500,80]];
    return {...CARV,GEARS:at?[3.79,2.32,1.62,1.27,1.00,.79]:[3.79,2.32,1.62,1.27,1.00,.79],FINAL:3.54,LIMIT:7200+rv,m:1540,a:1.12,b:1.43,Iz:2850,Ix:560,Iy:2180,h:.49,Mu:40,kf:43000,kr:36000,af:14500,ar:7800,Gf:1.60,Gr:1.78,Fb:1.16,Iw:2.8,If:1.35,Ie:.17*fw,cap:1800,idle:720,drag:.47,df:.035,lock:Math.min(1.12,.98*(lk||1)),tw:.055,sh:at?.27:.16,cutT:.035,kt:230000,asp:0,lag:1.0*[1,1.12,1.4][T],lk:gl,TQ:q(N)};
  }"""
new = """  if(k===5){
    // G35: engine selection changes the actual torque curve, rev limit, flywheel,
    // turbo response and engine inertia instead of only changing the garage label.
    const N=[
      [[0,90],[900,155],[1800,245],[2800,315],[3800,350],[4800,363],[5600,354],[6200,330],[6800,285],[7200,205],[7500,80]],
      [[0,92],[900,160],[1800,255],[2800,330],[3900,372],[5000,380],[5800,365],[6500,335],[7000,285],[7300,150]],
      [[0,100],[1000,180],[2200,285],[3400,370],[4500,420],[5600,415],[6500,380],[7100,320],[7500,170]],
      [[0,115],[1200,205],[2200,350],[3200,485],[4200,545],[5200,550],[6200,520],[7000,455],[7500,300],[7900,120]],
      [[0,125],[1200,230],[2200,400],[3200,590],[4200,700],[5200,715],[6200,680],[7000,590],[7600,390],[8000,140]]
    ][e];
    const boosted=e>=3;
    return {...CARV,GEARS:at?[3.79,2.32,1.62,1.27,1.00,.79]:[3.79,2.32,1.62,1.27,1.00,.79],FINAL:3.54,LIMIT:[7200,7300,7500,7800,8000][e]+rv,m:1540+(boosted?55:0),a:1.12,b:1.43,Iz:2850,Ix:560,Iy:2180,h:.49,Mu:40,kf:43000,kr:36000,af:14500,ar:7800,Gf:1.60,Gr:1.78,Fb:1.16,Iw:2.8,If:1.35,Ie:[.17,.16,.145,.22,.27][e]*fw,cap:[1800,1900,2100,2700,3300][e],idle:boosted?850:720,drag:.47,df:.035,lock:Math.min(1.12,.98*(lk||1)),tw:.055,sh:at?.27:boosted?.24:.16,cutT:.035,kt:230000,asp:boosted?0:1,lag:[1,1,1,1.35,1.55][e]*[1,1.12,1.4][T],lk:gl,TQ:q(N)};
  }"""
if old not in s:
    if new in s:
        print("G35 engine profiles already applied; no source patch needed.")
        raise SystemExit(0)
    raise SystemExit("Expected G35 engine block not found and updated block is absent; refusing to patch.")
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("Updated G35 engine profiles: 5 distinct torque curves and engine characteristics.")

# Trigger packaging after the build workflow update.

# Re-run packaging after correcting the workflow's no-change commit handling.
