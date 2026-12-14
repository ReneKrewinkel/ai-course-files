// Read-only analysis: never execute tasks or modify issue status.
export function resolveSkills(catalog, requested) {
  const map = new Map(catalog.map(s => [s.id, s]));
  if (map.size !== catalog.length) throw Error('DUPLICATE_SKILL');
  const ordered = [], active = new Set(), done = new Set();
  function visit(id) {
    if (active.has(id)) throw Error('DEPENDENCY_CYCLE');
    if (done.has(id)) return;
    if (!map.has(id)) throw Error('UNKNOWN_SKILL');
    active.add(id);
    for (const dep of map.get(id).dependencies) visit(dep);
    active.delete(id); done.add(id); ordered.push(id);
  }
  for (const id of requested) visit(id);
  return ordered;
}
export function selectSkills(catalog, row, language, budget, fixed, sizes) {
  if (!row) throw Error('UNKNOWN_ISSUE');
  if (!['javascript','python','both','none'].includes(language)) throw Error('INVALID_LANGUAGE');
  if (row.languageChoice === 'NOT_APPLICABLE' && language !== 'none') throw Error('DESIGN_LANGUAGE');
  const reasons = [];
  if (row.languageChoice !== 'NOT_APPLICABLE' && language === 'none') reasons.push('LANGUAGE_UNRESOLVED');
  const requested = [...row.skills];
  if (['javascript','both'].includes(language)) requested.push('S05');
  if (['python','both'].includes(language)) requested.push('S06');
  const ordered = resolveSkills(catalog, requested);
  if (![budget,fixed,...ordered.map(id=>sizes[id])].every(v=>Number.isSafeInteger(v)&&v>=0)) throw Error('INVALID_BUDGET');
  const total = fixed + ordered.reduce((sum,id)=>sum+sizes[id],0);
  if (!Number.isSafeInteger(total)) throw Error('INVALID_BUDGET');
  if (total > budget) reasons.push('CONTEXT_BUDGET');
  if (row.openQuestions.length) reasons.push('OPEN_QUESTIONS');
  if (row.dependencies.length) reasons.push('PREREQUISITES_UNVERIFIED');
  return {issueId:row.issueId,ordered,total,budget,reasons,status:reasons.length?'BLOCKED':'REVIEW_REQUIRED'};
}
