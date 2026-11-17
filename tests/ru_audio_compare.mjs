// Compare actual original/Russian WebAssembly audio, never write to hardware.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import crypto from 'node:crypto';
async function boot(path) {
 const {instance}=await WebAssembly.instantiate(fs.readFileSync(path),{});
 const e=instance.exports; e._initialize(); e.web_nor_erase(); e.web_boot(); e.web_master(1023); return e;
}
const [a,b]=await Promise.all(process.argv.slice(2,4).map(boot));
assert(a && b,'Pass original.wasm and Russian.wasm');
let frames=0; const digest=crypto.createHash('sha256');
function render(ms) {
 const n=Math.round(ms*44.1);
 for(let k=0;k<n;k+=128){ const m=Math.min(128,n-k); a.web_render(m); b.web_render(m);
  for(const channel of ['web_out_l','web_out_r']) {
   const x=new Uint8Array(a.memory.buffer,a[channel](),m*4);
   const y=new Uint8Array(b.memory.buffer,b[channel](),m*4);
   assert.deepEqual(y,x,`Audio differs at frame ${frames}, ${channel}`); digest.update(y);
  } frames+=m;
 }
}
render(1300);
for(let f=0;f<96;f++) {
 a.web_kid_friend_set(f); b.web_kid_friend_set(f); render(1600);
 for(const pc of [0,7,11]) {a.web_keys(1<<pc);b.web_keys(1<<pc);render(160);a.web_keys(0);b.web_keys(0);render(250);}
}
// FOLLOW keeps every note in all 34 original songs.
for(let s=0;s<34;s++)for(let i=0;i<256;i++)assert.equal(b.web_kid_song_key(s,i),a.web_kid_song_key(s,i));
console.log(`RU AUDIO: all 96 friends, three pitches each; ${frames} stereo frames byte-identical; all 34 song note sequences identical. SHA256 ${digest.digest('hex')}`);
