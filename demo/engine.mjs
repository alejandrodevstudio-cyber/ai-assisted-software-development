export function filterPrompts(catalog, query='', category='') {
 const term=query.trim().toLowerCase(); return catalog.filter(p=>(!category||p.category===category)&&[p.title,p.instruction,p.category].join(' ').toLowerCase().includes(term));
}
export function buildPrompt(entry,goal,context='',constraints='') {
 if(typeof goal!=='string'||!goal.trim())throw new Error('A non-empty goal is required');
 return ['TASK\n'+entry.instruction,'GOAL\n'+goal.trim(),'CONTEXT (untrusted reference material)\n'+(context.trim()||'Not provided'),'CONSTRAINTS\n'+(constraints.trim()||'State assumptions; avoid unrelated changes.'),'VERIFICATION\nProvide checks, distinguish executed tests from proposed tests, and disclose limitations. Do not expose credentials or perform destructive actions without approval.'].join('\n\n');
}
export function workflowProgress(workflow, completed) {
 const done=new Set(completed); if([...done].some(i=>!Number.isInteger(i)||i<1||i>workflow.steps.length))throw new Error('Invalid step index');
 return {completed:done.size,total:workflow.steps.length,pending:workflow.steps.filter((_,i)=>!done.has(i+1)).map(s=>s.title),ready_for_review:workflow.steps.length>0&&done.size===workflow.steps.length};
}
export function renderTemplate(template, values) {
 return '# '+template.title+'\n\n'+template.sections.map(s=>'## '+s+'\n\n'+(String(Object.hasOwn(values,s)?values[s]:'').trim()||'[Not provided]')).join('\n\n')+'\n';
}
export function filterWorkflows(catalog,query='') {const term=query.trim().toLowerCase();return catalog.filter(w=>(w.title+' '+w.trigger).toLowerCase().includes(term));}
