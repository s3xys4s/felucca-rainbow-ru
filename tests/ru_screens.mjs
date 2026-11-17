import fs from 'node:fs';
import assert from 'node:assert/strict';
const file=process.argv[2], out=process.argv[3]; fs.mkdirSync(out,{recursive:true});
const {instance}=await WebAssembly.instantiate(fs.readFileSync(file),{});
const e=instance.exports; e._initialize(); e.web_nor_erase(); e.web_boot();
function render(ms){let n=Math.round(ms*44.1);for(let k=0;k<n;k+=128)e.web_render(Math.min(128,n-k));}
function shot(name){ const src=new Uint16Array(e.memory.buffer,e.web_screen(),240*240), rgb=Buffer.alloc(src.length*3);
 for(let i=0;i<src.length;i++){let v=(src[i]&255)<<8|src[i]>>8;rgb[i*3]=(v>>11)*255/31;rgb[i*3+1]=((v>>5)&63)*255/63;rgb[i*3+2]=(v&31)*255/31;}
 fs.writeFileSync(`${out}/${name}.ppm`,Buffer.concat([Buffer.from('P6\n240 240\n255\n'),rgb])); }
render(2500);shot('greeting');
const notes=['c4ce','c4ce23','d0c5','d0c523','ccc8','d4c0','d4c023','d1cecbdc','d1cecbdc23','cbdf','cbdf23','d1c8'];
for(let pc=0;pc<12;pc++){e.web_keys(1<<(7+pc));render(220);let text=[];for(let i=0;i<32&&e.web_kid_txt(i);i++)text.push(e.web_kid_txt(i));
 assert.equal(Buffer.from(text).toString('hex'),notes[pc]);shot(`note_${String(pc).padStart(2,'0')}`);e.web_keys(0);render(1300);}
e.web_enc(1,1); render(200); e.web_enc(1,-1); // Enter ONE again to show its help card too.
for(let mode=0;mode<8;mode++){if(mode)e.web_enc(1,1);render(200);shot(`mode_${mode}_help`);render(7200);shot(`mode_${mode}`);}
for(let i=0;i<7;i++){e.web_enc(1,-1);render(100);}render(8000); // Mode selector clamps; return to ONE.
for(const [friend,label,want] of [[6,'goo','c3d3'],[7,'goobert','c3d3c1c5d0d2'],[11,'april','ddc9cfd0c8cb'],[23,'slimy','d1cbc0c9ccc8']]) {
 e.web_kid_friend_set(friend);render(1700);shot(`name_${label}`);
 let text=[];for(let i=0;e.web_kid_txt(i);i++)text.push(e.web_kid_txt(i));
 assert.equal(Buffer.from(text).toString('hex'),want);
}
e.web_keys(1);render(220);
assert.equal(Buffer.from(Array.from({length:2},(_,i)=>e.web_kid_txt(i))).toString('hex'),'d4c0');
shot('first-key-fa');e.web_keys(0);render(1300);
e.web_kid_friend_set(28);
for(let i=0;i<5;i++){e.web_enc(1,1);render(100);}render(8000);
for(let pc=0;pc<12;pc++) {
 e.web_keys(1<<(7+pc));render(220);shot(`follow_note_${String(pc).padStart(2,'0')}`);
 e.web_keys(0);render(1300);
}
console.log('RU screenshots: all 12 note labels asserted; greeting and all eight modes captured.');
