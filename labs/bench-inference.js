const N=4096,ROUNDS=25;
const rows=Array.from({length:N},(_,i)=>[900+i%701,90+(17*i)%71]);
const packets=rows.map(r=>JSON.stringify(r));
function score([mv,ma]){return 2*mv+3*ma>=2800?1:0;}
function pass(parse){let count=0;for(let i=0;i<N;i++)count+=score(parse?JSON.parse(packets[i]):rows[i]);return count;}
function verify(){for(let i=0;i<N;i++)if(score(rows[i])!==score(JSON.parse(packets[i])))return false;return true;}
function run(){if(!verify())throw Error('Predictions differ.');
 for(let i=0;i<3;i++){pass(false);pass(true);}
 const samples=[[],[]];let checksum=0;
 for(let r=0;r<ROUNDS;r++){for(const k of r%2?[1,0]:[0,1]){const start=performance.now();checksum=pass(Boolean(k));samples[k].push(performance.now()-start);}}
 return {checksum,stats:samples.map(a=>{a.sort((x,y)=>x-y);return [a[12],a[Math.ceil(.95*a.length)-1]];})};
}
console.log(JSON.stringify(run(),null,2));
