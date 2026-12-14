export const cosineSimilarity = (a,b) => {
    if (!a.length || a.length !== b.length) throw new Error('Ongeldige dimensies');
    let dot = 0, aa = 0, bb = 0;
    for (let i=0;i<a.length;i++) {dot += a[i]*b[i]; aa += a[i]**2; bb += b[i]**2;}
    if (!aa || !bb) throw new Error('Nulvector');
    return dot / (Math.sqrt(aa)*Math.sqrt(bb));
};
console.log(cosineSimilarity([3,4],[6,8]),cosineSimilarity([1,0],[0,1]),cosineSimilarity([1,0],[-1,0]));
