export const presets = [
 {title:'Plan a feature',id:'requirements-01',goal:'Define a CSV export feature for a sample inventory app.',context:'A local Python application with synthetic inventory records.',constraints:'Specify non-goals and measurable acceptance criteria.'},
 {title:'Design a component',id:'architecture-01',goal:'Design a reusable inventory validation component.',context:'Python standard library; existing CLI interface.',constraints:'Explain boundaries and dependency direction.'},
 {title:'Debug a failure',id:'debugging-01',goal:'Reproduce an empty-list calculation failure.',context:'A synthetic function divides a sum by the number of items.',constraints:'Provide a minimal reproduction before proposing a fix.'},
 {title:'Plan unit tests',id:'testing-01',goal:'Plan unit tests for an inventory quantity validator.',context:'Inputs are integers; negative quantities are invalid.',constraints:'Include boundary and invalid-input cases.'},
 {title:'Refactor safely',id:'code-review-02',goal:'Simplify a record filtering function.',context:'Preserve output order and do not mutate inputs.',constraints:'Describe regression tests before editing.'}
];
export function searchResources(data,query,group='') {
 const words=query.trim().toLowerCase().split(/\s+/).filter(Boolean);
 if(!words.length)return [];
 const groups=[['prompts','Prompt Library'],['workflows','Workflows'],['templates','Templates'],['quality','Code Review'],['cases','Case Studies']];
 return groups.flatMap(([key,page])=>(data[key]||[]).map(item=>({key,page:key==='quality'&&item.category==='Security'?'Security':page,item}))).filter(r=>(!group||r.key===group)&&words.every(w=>JSON.stringify(r.item).toLowerCase().includes(w)));
}
export function pageSlice(items,page=1,size=12){if(!Number.isInteger(size)||size<1)throw new Error('Invalid page size');const pages=Math.max(1,Math.ceil(items.length/size));const current=Math.max(1,Math.min(pages,Number.isInteger(page)?page:1));return {items:items.slice((current-1)*size,current*size),current,pages,total:items.length};}
