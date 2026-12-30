/* Conceptual mine section • arbitrary geometry and dimensions. Runs entirely offline. */
(function(){
'use strict';
const {abs, sin, cos, PI, max, min, round, sqrt, exp, floor, hypot, pow}=Math, tau=2*PI;
function drawMine(canvas, options={}) {
 const {mix=40,volume=62000,capacity=68000,water=34000,open=true,angle=0}=options;
 const w=canvas.clientWidth||760, h=canvas.clientHeight||440, d=min(3,window.devicePixelRatio||1);
 if(canvas.width!==round(w*d)) canvas.width=round(w*d);
 if(canvas.height!==round(h*d)) canvas.height=round(h*d);
 const ctx=canvas.getContext("2d");
 const mini=w<520, S=min(w/900,h/505), shift=h/(2*S), left=w/(2*S);
 ctx.setTransform(d,0,0,d,0,0);
 ctx.clearRect(0,0,w,h);ctx.translate(w/2,h/2);ctx.scale(S,S);ctx.translate(-450,-252.5);
 ctx.lineJoin="round";ctx.lineCap="round";
 const th=angle*PI/180, C=cos(th), D=sin(th);
 let seed=795;
 const rand=()=>((seed=(seed*16807)%2147483647)-1)/2147483646;
 const point=([x,y,z=0])=>[450+C*x-D*y,257+.55*(D*x+C*y)-.84*z];
 const depth=([x,y])=>D*x+C*y;
 const tint=(color,adj)=>{let n=parseInt(color.slice(1),16); const b=v=>min(255,max(0,round((v&255)+adj)));return '#'+((1<<24)+(b(n>>16)<<16)+(b(n>>8)<<8)+b(n)).toString(16).slice(1)};
 const path=(arr,close=true)=>{ctx.beginPath();let a=arr[0];ctx.moveTo(a[0],a[1]);for(let i=1;i<arr.length;i++)ctx.lineTo(arr[i][0], arr[i][1]);if(close)ctx.closePath()};
 const fill=(arr,col,edge=.7)=>{path(arr);ctx.fillStyle=col;ctx.fill();if(edge){ctx.strokeStyle=col;ctx.lineWidth=edge;ctx.stroke()}};
 const poly=(arr,col,edge=.7)=>fill(arr.map(point),col,edge);
 const line=(arr,col,sw=1,dash=[])=>{path(arr.map(point),false);ctx.strokeStyle=col;ctx.lineWidth=sw;ctx.setLineDash(dash);ctx.stroke();if(dash.length)ctx.setLineDash([])};
 const oval=(x,y,rx,ry,z=0,noise=0,n=64)=>Array.from({length:n},(_,j)=>{const a=j*tau/n, u=1+noise*(.65*sin(3*a+1.4)+.4*sin(5*a-.5)+.24*sin(9*a)); return [x+rx*cos(a)*u,y+ry*sin(a)*u,z]});
 const wall=(lo,hi,col,inside=false,light=18)=>{
  for(let i=0;i<lo.length;i++){
   const j=(i+1)%lo.length, a=lo[i], b=lo[j];
   if((point(b)[0]-point(a)[0]>0)!==inside)continue;
   const l=hypot(b[0]-a[0],b[1]-a[1])||1, factor=(b[1]-a[1])/l*(inside?1:-1);
   poly([a,b,hi[j],hi[i]],tint(col,light*factor+(rand()-.5)*3));
  }
 };
 const box=(x,y,z,dx,dy,dz,color,roof='#dfeae6')=>{
  const rect=lev=>[[x,y,lev],[x+dx,y,lev],[x+dx,y+dy,lev],[x,y+dy,lev]];
  wall(rect(z),rect(z+dz),color,false,32);poly(rect(z+dz),roof);
 };
 const proj=(p,dx,dy,dz)=>[p[0]+dx,p[1]+dy,p[2]+dz];
 const ground=(x,y)=>{
  const bump=(X,Y,A,B)=>exp(-(((x-X)/A)**2+((y-Y)/B)**2));
  const n=sin(.041*x+.031*y)+.6*sin(.073*y-.016*x)+.42*sin(.085*x+.082*y)+.25*cos(.154*x-.09*y);
  let z=97*bump(-64,-218,117,60)+65*bump(-239,-210,90,46)+42*bump(185,-224,90,46)+36*bump(46,-134,77,82)+44*bump(-348,47,43,124)+24*bump(348,123,61,77)+20*bump(-238,170,57,62)+14*bump(90,229,42,28);
  return max(0,z*(1+n*.16)+3*n-6);
 };
 const border=[[-375,-120],[-318,-205],[-222,-239],[-78,-264],[48,-244],[190,-227],[321,-171],[377,-76],[387,58],[321,163],[241,220],[113,242],[-42,255],[-185,226],[-309,155],[-381,57]];
 const rim=border.flatMap((a,j)=>{
  let b=border[(j+1)%border.length], count=round(hypot(a[0]-b[0],a[1]-b[1])/7);
  return Array.from({length:count},(_,k)=>{let x=a[0]+(b[0]-a[0])*k/count,y=a[1]+(b[1]-a[1])*k/count;return [x,y,ground(x,y)]});
 });
 const level=z=>rim.map(([x,y])=>[x,y,z]);
 ctx.save();ctx.shadowColor='#213d3750';ctx.shadowBlur=22*S*d;ctx.shadowOffsetY=10*S*d;
 poly(level(-28),'#68736a');ctx.restore();
 wall(level(-29),level(-23),'#626c60');
 wall(level(-23),level(-15),'#918877');
 wall(level(-15),level(-11),'#a49c87');
 wall(level(-11),rim,'#b7ab8e');
 ctx.save();
 path(rim.map(point));ctx.clip();
 poly(rim,'#c6c6a7');
 // Triangulated relief
 const grid=[];
 for(let j=0;j<62;j++){
  let row=[];
  for(let i=0;i<83;i++){
   let x=i*10-410+rand()*5, y=j*10-309+rand()*5;
   row.push([x,y,ground(x,y)]);
  }grid.push(row);
 }
 function tri(a,b,c){
  const x=(a[0]+b[0]+c[0])/3,y=(a[1]+b[1]+c[1])/3,z=(a[2]+b[2]+c[2])/3;
  if(z<1 && (hypot((x+170)*.89,y+54)<146||hypot(x-217,(y+55)*.88)<115))return;
  const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2];
  const nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;
  const slope=(-.72*nx+.17*ny+.72*nz)/hypot(nx,ny,nz);
  const meadow=y< -132||x< -284||y>208||x>312||z>3;
  let col=z>71?'#b5b79e':z>42?'#8b9a81':z>19?'#90a17f':meadow?'#a4b28e':'#d6caad';
  poly([a,b,c],tint(col,(slope-.61)*69+rand()*6),.85);
  const l=Math.ceil(min(a[2],b[2],c[2])/10)*10;
  for(let t=l;t<max(a[2],b[2],c[2]);t+=10)if(t>1){
   let p=[];for(let [u,v] of [[a,b],[b,c],[c,a]]) if((u[2]<t)!==(v[2]<t)){
    const f=(t-u[2])/(v[2]-u[2]);p.push([u[0]+f*(v[0]-u[0]),u[1]+f*(v[1]-u[1]),t])
   }
   if(p.length===2)line(p,'#fffde94a',.78)
  }
 }
 for(let j=0;j<grid.length-1;j++)for(let i=0;i<grid[0].length-1;i++){
  const a=grid[j][i],b=grid[j][i+1],c=grid[j+1][i],e=grid[j+1][i+1];
  tri(a,b,c);tri(c,b,e)
 }
 ctx.restore();
 // Water and sand basin. The surface is schematic, the quantity comes from the simulation.
 const tail=(f,z=0)=>oval(216,-57,140*f,134*f,z,.108,80);
 const full=capacity>0?volume/capacity:1;
 poly(tail(1.07),'#b6a68b');wall(tail(1.06),tail(.96,11),'#867968');
 poly(tail(.96,11),'#c2b399');
 wall(tail(.89,4),tail(.92,11),'#867961',true);
 poly(tail(.89,4),'#d8ceb1');
 for(let i=0;i<5;i++)poly(oval(222-i*2,-64-i*3,118-i*4,102-i*4,4,.1),'#'+['d2c7ae','c3c3ac','b8bdac','a9c1b3','91c1b4'][i]);
 const q=.75+.25*max(.3,min(1,full)),pool=oval(214,-72,q*99,q*85,5,.135,90);
 path(pool.map(point));ctx.save();ctx.clip();
 const p=point([213,-72,6]), g=ctx.createLinearGradient(p[0]-12,p[1]-53,p[0]+9,p[1]+51);
 g.addColorStop(0,'#157277');g.addColorStop(.55,'#269c9e');g.addColorStop(1,'#5ebeb0');ctx.fillStyle=g;ctx.fillRect(p[0]-185,p[1]-115,370,230);
 for(let i=0;i<125;i++){let x=p[0]+rand()*207-105,y=p[1]+rand()*110-52;fill([[x,y],[x+rand()*17,y],[x+4,y+.58]],'#f7fff958',0)}
 ctx.restore();line(pool.concat([pool[0]]),'#ccf5e5',1.2);
 const dyke=tail(.94,11);line([...dyke,dyke[0]],'#f6e3b9',3.7);
 line([...dyke,dyke[0]],'#a08b6c',.9,[4,5]);
 // Benched pit
 const pit=(u,a)=>{const r=(1-.107*u)*(1+.065*sin(3*a+2)+.032*sin(5*a-.6)+.021*sin(9*a)+.018*cos(13*a));
 return [-160+159*r*cos(a)+u*1.4,-57+145*r*sin(a)-u*2.1,-u*8]};
 const ring=(u,z)=>Array.from({length:98},(_,j)=>{let a=pit(u,tau*j/98);a[2]=z;return a});
 poly(ring(-.24,0),'#ae9d7f');
 for(let i=0;i<7;i++){
  const out=ring(i,-8*i),bed=ring(i+.54,-8*(i+1)),dwn=ring(i+1,-8*(i+1));
  poly(out,tint('#786c5c',-i*5));
  wall(bed,out,tint('#99846d',-i*6),true,35);
  poly(bed,tint('#e5cba0',-i*8));
  line([...bed,bed[0]],tint('#eadaba',-i*7),1);
  poly(dwn,tint('#867669',-i*6));
 }
 poly(ring(7,-56),'#726f63');
 const ramp=Array.from({length:145},(_,i)=>pit(i/21,1.75+6.9*i/144));
 line(ramp,'#816b52',6.9);line(ramp,'#eed2a3',4.9);
 const foreground=ring(0,0);
 line([...foreground,foreground[0]],'#f1dfbd',1.6);
 // Roads, closure benches, belt, pipe
 const road=a=>{line(a,'#a69276',14);line(a,'#f0d5a9',10.8);line(a,'#ac977a',.9,[4,5])};
 road([pit(0,1.75),[-199,94],[-182,114],[-117,119],[-43,98],[1,80],[49,58],[90,37],dyke[29]]);
 road([[-177,112],[-163,146],[-113,179],[-31,191],[9,173],[29,112],[40,59]]);
 road([[42,65],[65,89],[66,137],[95,160],[157,163],[199,157]]);
 const bench=[[94,93],[193,75],[280,95],[292,131],[251,175],[218,198],[139,189],[89,153]];
 function section(f,z){return bench.map(([x,y])=>[191+(x-191)*f,136+(y-136)*f,z])}
 let bot=section(1.03,0);
 for(let i=0;i<3;i++){
  let hi=section(.974-.094*i,6*i+6);
  wall(bot,hi,open?'#648554':'#ae8762',false,20);poly(hi,open?'#adbf83':'#e5c091');line([...hi,hi[0]],'#f4e7be',1.5);bot=section(.937-.094*i,6*i+6)
 }
 const patch=section(.75,18);
 poly(patch,open?'#8eae61':'#d3a471');
 ctx.save();path(patch.map(point));ctx.clip();
 for(let j=0;j<24;j++)line([[70,73+j*7,18],[310,42+j*7,18]],open?'#6d984d':'#c09160',2.6);
 ctx.restore();
 const route=[[33,67],[60,95],[66,126],[93,143,4],[123,149,13],[159,148,18],[188,143,18]];
 line(route,'#f9ecbc',8);line(route,open?'#128150':'#a94720',4,open?[]:[7,4]);
 if(!open){line([[113,135,10],[107,158,10]],'#fcf7ed',5);line([[113,135,10],[107,158,10]],'#cc4e26',4,[4,3]);}
 const pipe=[[34,20,3],[65,-1,3],[102,-35,14],[128,-44,11],[159,-61,6]];
 line(pipe,'#214a45',6);line(pipe,'#7adad3',3);
 const heap=(x,y,r,col)=>{
  poly(oval(x+7,y+4,r*1.24,r*.81,1,.07),'#78684770');
  poly(oval(x,y,r*1.14,r*.8,1,.07),'#a99982');
  let base=oval(x,y,r,.67*r,1,.06,30),top=oval(x-6,y-3,r*.24,r*.19,r*.58,.12,30);
  for(let n=0;n<30;n++){
   let j=(n+1)%30,
    a=base[n],b=base[j],f=top[n],g=top[j];
   if(depth(a)>depth([x,y])-r*.24){
    let k=-(a[0]-x)/r*42+rand()*18;
    poly([a,b,f],tint(col,k));poly([b,g,f],tint(col,k-8));
   }
  }poly(top,tint(col,33));
 };
 const conveyor=(a,b)=>{
  line(a,'#384944',6);line(a,'#788680',4);line(a,'#dfe3d9',1.7,[2,5]);
  for(let p of a)line([p,[p[0],p[1],0]],'#43564e',1.7);
 };
 conveyor([[-145,136,12],[-107,107,15],[-78,85,18],[-44,60,20],[18,41,24]]);
 conveyor([[-61,151,13],[-38,113,17],[-12,79,21],[18,41,24]]);
 // Mill and ancillary structures
 function build(x,y,dx,dy,h,col,roof){
  poly([[x,y],[x+dx,y],[x+dx+15,y+8],[x+dx+15,y+dy+6],[x+13,y+dy+8],[x,y+dy]],'#6a604f54');
  box(x,y,0,dx,dy,h,col,roof);
  for(let j=3;j<dx-1;j+=4)line([[x+j,y,h+.4],[x+j,y+dy,h+.4]],'#f1f6eb87',.8);
  for(let i=2;i<dx-3;i+=6)box(x+i,y+dy, h*.5,4,1,5,'#244c52','#b5c3ba');
  line([[x,y+dy,h*.85],[x+dx,y+dy,h*.85]],'#efc45a',2);
 }
 build(-9,1,46,35,31,'#638182','#d7e4df');
 build(32,23,35,31,19,'#668081','#c1cfcd');
 build(-2,38,30,22,15,'#a16e45','#d69252');
 for(let x of [2,18]){
  let lo=oval(x,-4,6,6,26),hi=oval(x,-4,6,6,46);
  wall(lo,hi,'#8a9997');poly(hi,'#c0d1cf');poly(oval(x,-4,4,4,46),'#51615d')
 }
 for(let i=0;i<3;i++){
  let x=8+18*i,lo=oval(x,72,8,8,0),hi=oval(x,72,8,8,9);
  wall(lo,hi,'#779a95');poly(hi,'#d5ddda');poly(oval(x,72,6.4,6.4,9),'#23767a');
  line([[x-7,72,10],[x+7,72,10]],'#f2bf4e',1.6);
 }
 heap(-141,145,39+mix*.08,'#be6e32');heap(-56,146,39+(100-mix)*.08,'#818783');
 function truck(x,y,z=0){
  box(x,y,z,12,6,3,'#474536','#393b31');
  box(x-1,y-1,z+3,10,8,4,'#df932c','#ffce55');box(x+9,y,z+3,4,6,3,'#4a605c','#ffce55');
 }
 truck(-118,112);truck(-13,181);truck(60,119);truck(-219,61);
 // Schematic data labels track rotating geometry. Their screen positions stay legible.
 const en=document.documentElement.lang==="en";
 const format=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,en?',':'.');
 const labelScale=mini?min(1.48,max(1.13,.65/S)):min(1.14,max(.94,.78/S));
 function tag(x,y,target,title,value,accent,top){
  const [px,py]=point(target),ls=labelScale, font='"Segoe UI",Arial,sans-serif';
  ctx.font='600 '+(14*ls)+'px '+font;
  let tw=ctx.measureText(title).width;
  ctx.font='bold '+(17*ls)+'px '+font;
  const W=max(tw,ctx.measureText(value).width)+29*ls,H=(value?54:34)*ls;
  const hy=top?y+H:y-H;
  ctx.strokeStyle='#274f49';ctx.lineWidth=1.35*ls;
  path([[px,py],[x,hy+(top?13:-13)*ls],[x,hy]],false);ctx.stroke();
  ctx.beginPath();ctx.arc(px,py,5*ls,0,tau);ctx.fillStyle=accent;ctx.fill();ctx.strokeStyle='white';ctx.lineWidth=2*ls;ctx.stroke();
  y=top?y:y-H;
  ctx.save();ctx.shadowColor='#13383023';ctx.shadowBlur=8*S*d;ctx.shadowOffsetY=3*S*d;
  ctx.beginPath();ctx.roundRect(x-W/2,y,W,H,7*ls);ctx.fillStyle='#fffffffa';ctx.fill();
  ctx.restore();ctx.strokeStyle='#ceded7';ctx.lineWidth=1;ctx.stroke();
  ctx.textAlign='center';ctx.textBaseline='middle';
  ctx.fillStyle='#294941';ctx.font='600 '+(14*ls)+'px '+font;ctx.fillText(title,x,y+17*ls);
  if(value){ctx.fillStyle=accent;ctx.font='bold '+(17*ls)+'px '+font;ctx.fillText(value,x,y+37*ls)}
 }
 const ty=mini?8:22,by=505-ty;
 tag(140,ty+6,[-192,-76,-38],en?'Pit':'Tajo','','#977252',true);
 tag(450,ty,[18,17,31],en?'Plant · fresh water':'Planta · agua fresca',format(water)+' m³','#126976',true);
 tag(748,ty,[231,-58,5],en?'Tailings':'Relaves',format(volume)+' m³',volume>capacity?'#b83f24':'#006d6b',true);
 const share=x=>(Math.round(x*10)/10).toString().replace('.',',');
 tag(245,by,[-97,166,0],en?'Stockpile blend':'Mezcla de acopios','A '+share(mix)+' %  ·  B '+share(100-mix)+' %','#924417',false);
 tag(653,by,[196,137,18],en?'Cover material':'Cobertura',open?(en?'Direct route':'Ruta directa'):(en?'Rehandling':'Remanejo'),open?'#2c714e':'#b84322',false);
}
window.drawTailingsMine=drawMine;
})();
