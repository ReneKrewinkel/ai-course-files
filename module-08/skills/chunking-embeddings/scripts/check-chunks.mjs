// Module 04 contract proposal: Unicode White_Space and no isolated surrogates.
export function chunkText(text,size=500,overlap=100) {
    if(typeof text!=='string'||Array.from(text).some(c=>{const n=c.codePointAt(0);return n>=0xD800&&n<=0xDFFF;})) throw Error('INVALID_TEXT');
    if(!Number.isSafeInteger(size)||size<=0||!Number.isSafeInteger(overlap)||overlap<0||overlap>=size) throw Error('INVALID_CHUNK_CONFIG');
    const blank=s=>/^\p{White_Space}*$/u.test(s);
    if(blank(text))return [];
    const points=Array.from(text),chunks=[];
    for(let start=0;start<points.length;) {
      const end=Math.min(start+size,points.length),chunk=points.slice(start,end).join('');
      if(!blank(chunk))chunks.push(chunk);
      if(end===points.length)break;
      start=end-overlap;
    }
    return chunks;
}

export function checkEmbedding(vector,dimension){return Number.isSafeInteger(dimension)&&dimension>0&&Array.isArray(vector)&&vector.length===dimension&&vector.every(v=>typeof v==='number'&&Number.isFinite(v));}

const checks = [JSON.stringify(chunkText('ABCDEFGHIJ',4,1))==='["ABCD","DEFG","GHIJ"]',JSON.stringify(chunkText('A😀B',2,0))==='["A😀","B"]',chunkText('   ',4,1).length===0,checkEmbedding([0.1,0.2],2),!checkEmbedding([0.1],2)];
try {chunkText('abc',2,2);checks.push(false);} catch(e) {checks.push(e.message==='INVALID_CHUNK_CONFIG');}
console.log(JSON.stringify({checks:checks.length,passed:checks.filter(Boolean).length,mode:'LOCAL_EXERCISE'},null,2));
if (!checks.every(Boolean)) process.exitCode=1;
