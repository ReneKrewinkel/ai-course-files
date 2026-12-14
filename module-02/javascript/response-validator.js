export const validateResponse = (r,sources) => {
    if (!r || typeof r!=='object' || Array.isArray(r) || Object.keys(r).length!==3 || typeof r.answer!=='string' || !r.answer.trim() || !Array.isArray(r.sources)) return false;
    if (!r.sources.every(id=>typeof id==='string' && sources.some(s=>s.reference===id))) return false;
    return r.status==='answered' ? r.sources.length>0 : r.status==='insufficient_context' && r.sources.length===0;
};
