// Pure local course lab: no external calls, no tool execution, no authority.
// This schema subset covers our bundled contract and MCP tool schema keywords only.
export const obj = v => v !== null && typeof v === 'object' && !Array.isArray(v);
const text = v => typeof v === 'string' && v.trim().length > 0;
const own = (o,k) => Object.hasOwn(o,k);
const same = (a,b) => JSON.stringify(a)===JSON.stringify(b); // const/enum values here are primitive
const uniq = a => new Set(a.map(x=>JSON.stringify(x))).size === a.length;
export function shapeErrors(value, schema, path='$') {
    const e=[];
    if (!obj(schema)) return [path+':SCHEMA'];
    const type=schema.type;
    const valid=type===undefined || (type==='object'&&obj(value)) || (type==='array'&&Array.isArray(value)) ||
      (type==='string'&&typeof value==='string') || (type==='boolean'&&typeof value==='boolean') ||
      (type==='integer'&&Number.isSafeInteger(value)) || (type==='number'&&typeof value==='number'&&Number.isFinite(value));
    if (!valid) return [path+':TYPE'];
    if (own(schema,'const')&&!same(value,schema.const)) e.push(path+':CONST');
    if (schema.enum&&!schema.enum.some(x=>same(x,value))) e.push(path+':ENUM');
    if (typeof value==='string') {
      const n=Array.from(value).length;
      if (schema.minLength!==undefined&&n<schema.minLength) e.push(path+':MIN_LENGTH');
      if (schema.maxLength!==undefined&&n>schema.maxLength) e.push(path+':MAX_LENGTH');
      if (schema.pattern&&!new RegExp(schema.pattern,'u').test(value)) e.push(path+':PATTERN');
    }
    if (typeof value==='number') {
      if (schema.minimum!==undefined&&value<schema.minimum) e.push(path+':MINIMUM');
      if (schema.maximum!==undefined&&value>schema.maximum) e.push(path+':MAXIMUM');
    }
    if (Array.isArray(value)) {
      if (schema.minItems!==undefined&&value.length<schema.minItems) e.push(path+':MIN_ITEMS');
      if (schema.uniqueItems&&!uniq(value)) e.push(path+':UNIQUE_ITEMS');
      if (schema.items) value.forEach((v,i)=>e.push(...shapeErrors(v,schema.items,`${path}[${i}]`)));
    }
    if (obj(value)) {
      for (const k of schema.required||[]) if (!own(value,k)) e.push(path+'.'+k+':REQUIRED');
      for (const k of Object.keys(value)) {
        if (schema.properties&&own(schema.properties,k)) e.push(...shapeErrors(value[k],schema.properties[k],path+'.'+k));
        else if (schema.additionalProperties===false) e.push(path+'.'+k+':EXTRA');
      }
    }
    return e.sort();
}

// Deliberately restricted frontmatter dialect used by this course's generated files.
// A general YAML document may be valid even when this parser refuses it.
export function parseCourseHeader(raw) {
    if (typeof raw!=='string') throw Error('HEADER_FORMAT');
    const lines=raw.replace(/\r\n/g,'\n').split('\n');
    const end=lines.indexOf('---',1);
    if (lines[0]!=='---'||end!==7||lines[3]!=='metadata:') throw Error('HEADER_FORMAT');
    const expected=['name: ','description: ','  course-id: ','  version: ','  status: '];
    const values=[lines[1],lines[2],lines[4],lines[5],lines[6]];
    if (!values.every((v,i)=>v.startsWith(expected[i]))) throw Error('HEADER_FORMAT');
    try {
      const [name,desc,id,version,status]=values.map((v,i)=>i===0?v.slice(expected[i].length):JSON.parse(v.slice(expected[i].length)));
      if (![name,desc,id,version,status].every(v=>typeof v==='string')) throw Error();
      return {name,description:desc,metadata:{'course-id':id,version,status},body:lines.slice(end+1).join('\n')};
    } catch {throw Error('HEADER_FORMAT');}
}
const sections=['Role and objective','Activation and scope','Inputs','Outputs','Rules','Procedure','Tool policy','Stop conditions','Quality gates','Completion evidence','Example and resources'];
export function checkSkill(raw,contract,expectedName,schema) {
    const errors=shapeErrors(contract,schema);
    if (errors.length) return errors;
    let h;
    try {h=parseCourseHeader(raw);} catch {return ['HEADER_FORMAT'];}
    if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(h.name)||h.name.length>64||h.name!==expectedName||h.name!==contract.name) errors.push('NAME');
    if (!text(h.description)||Array.from(h.description).length>1024) errors.push('DESCRIPTION');
    if (h.metadata['course-id']!==contract.id||h.metadata.version!==contract.version||h.metadata.status!==contract.status) errors.push('METADATA');
    if (contract.traceability.candidateId!==contract.id) errors.push('CANDIDATE_ID');
    if (contract.dependencies.includes(contract.id)) errors.push('SELF_DEPENDENCY');
    const lines=h.body.split('\n');
    for (const section of sections) if (lines.filter(s=>s==='## '+section).length!==1) errors.push('SECTION:'+section);
    if (lines.length>500) errors.push('BODY_LENGTH'); // course policy, not a universal hard standard
    if (!uniq(contract.rules.map(r=>r.id))) errors.push('DUPLICATE_RULE');
    if (!uniq(contract.qualityGates.map(g=>g.id))) errors.push('DUPLICATE_GATE');
    for (const rule of contract.rules) {
      if (!new RegExp('^'+contract.id+'-R[0-9]{2}$').test(rule.id)) errors.push('RULE_ID:'+rule.id);
      if (!lines.includes(`- \`${rule.id}\` **${rule.level}**: ${rule.text}`)) errors.push('RULE_MISMATCH:'+rule.id);
    }
    for (const gate of contract.qualityGates) {
      if (!new RegExp('^'+contract.id+'-G[0-9]{2}$').test(gate.id)) errors.push('GATE_ID:'+gate.id);
      if (!lines.includes(`- \`${gate.id}\` — ${gate.name}: ${gate.criterion} Evidence: ${gate.evidence}`)) errors.push('GATE_MISMATCH:'+gate.id);
    }
    for (const level of ['MUST','MUST NOT','SHOULD','MAY']) if (!contract.rules.some(r=>r.level===level)) errors.push('LEVEL:'+level);
    return [...new Set(errors)].sort();
}
export function checkGraph(catalog) {
    const map=new Map(catalog.map(s=>[s.id,s]));
    if (map.size!==catalog.length) return ['DUPLICATE_SKILL'];
    const active=new Set(),done=new Set(),errors=new Set();
    function visit(id) {
      if (active.has(id)) {errors.add('CYCLE:'+id);return;}
      if (done.has(id)) return;
      const s=map.get(id);if (!s){errors.add('UNKNOWN_DEPENDENCY:'+id);return;}
      active.add(id);for(const d of s.dependencies)visit(d);active.delete(id);done.add(id);
    }
    catalog.forEach(s=>visit(s.id));return [...errors].sort();
}

// Scope MUST come from a trusted reviewer; this function checks its data shape,
// not reviewer identity, evidence authenticity or actual tool permission.
export function reviewEvidence(contract, report, scope) {
    const errors=[];
    const ids=contract.qualityGates.map(g=>g.id);
    const fail=reason=>({status:'BLOCKED',reasons:[reason]});
    if (!obj(scope)||scope.skillId!==contract.id||!text(scope.revision)||!Array.isArray(scope.requiredGates)||!obj(scope.excludedGates)) return fail('SCOPE_INVALID');
    const excluded=Object.keys(scope.excludedGates), partition=[...scope.requiredGates,...excluded];
    if (!scope.requiredGates.length||!uniq(partition)||partition.length!==ids.length||partition.some(id=>!ids.includes(id))||excluded.some(id=>!text(scope.excludedGates[id]))) return fail('SCOPE_PARTITION');
    if (!obj(report)||report.skillId!==contract.id||report.revision!==scope.revision||!Array.isArray(report.results)) return fail('REPORT_INVALID');
    const seen=new Set();
    for(const result of report.results) {
      if (!obj(result)||!ids.includes(result.gateId)||seen.has(result.gateId)) {errors.push('UNEXPECTED_OR_DUPLICATE_GATE');continue;}
      const id=result.gateId;seen.add(id);
      if (result.revision!==scope.revision) errors.push(id+':REVISION');
      if (scope.requiredGates.includes(id)) {
        if (result.status!=='PASS') errors.push(id+':NOT_PASS');
        if (![result.method,result.observed,result.artifact].every(text)) errors.push(id+':EVIDENCE_MISSING');
      } else if (result.status!=='NOT_APPLICABLE'||result.observed!==scope.excludedGates[id]) errors.push(id+':EXCLUSION_MISMATCH');
    }
    for (const id of ids) if (!seen.has(id)) errors.push(id+':MISSING');
    return {status:errors.length?'BLOCKED':'READY_FOR_HUMAN_REVIEW',reasons:[...new Set(errors)].sort()};
}

// Only the read-only search tool is exercised here. This previews a request;
// it does not dispatch, authenticate a user or authorize real network access.
export function previewSearch(request,policy,tools) {
    const reject=reason=>({status:'DENIED',reasons:[reason]});
    if (!obj(request)||request.server!=='knowledge-fixture'||request.tool!=='search_knowledge') return reject('UNKNOWN_TOOL_OR_SERVER');
    if (!obj(policy)||policy.server!=='knowledge-fixture'||policy.mode!=='fixture-read-only'||!Array.isArray(policy.allowedTools)||!policy.allowedTools.includes(request.tool)) return reject('PERMISSION');
    const spec=tools.find(t=>t.name===request.tool);
    if (!spec) return reject('SCHEMA_UNAVAILABLE');
    const errors=shapeErrors(request.arguments,spec.inputSchema);
    if (errors.length) return {status:'DENIED',reasons:errors};
    if (!text(request.arguments.query)) return reject('BLANK_QUERY');
    return {status:'PREVIEW_ONLY',reasons:[]};
}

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
