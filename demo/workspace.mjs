export function progressSummary(workflows, progress, prompts, favorites) {
 let total=0, completed=0, ready=0;
 for(const w of workflows){const n=w.steps.length;const done=new Set([...(progress.get(w.id)||[])].filter(i=>Number.isInteger(i)&&i>=1&&i<=n));total+=n;completed+=done.size;if(n&&done.size===n)ready++;}
 return {total,completed,ready,favorites:prompts.filter(p=>favorites.has(p.id)).length};
}
// Lightweight Python lexical highlighting; all tokens must be rendered as text.
export function tokenizePython(source){const pattern=/(#[^\n]*|"""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|\b(?:def|return|if|else|for|in|import|from|raise|not|None|True|False|with|as|try|except|class|and|or)\b|\b\d+(?:\.\d+)?\b)/g;let end=0;const out=[];for(const m of source.matchAll(pattern)){if(m.index>end)out.push({kind:'plain',text:source.slice(end,m.index)});const text=m[0];out.push({kind:text.startsWith('#')?'comment':/^['"]/.test(text)?'string':/^\d/.test(text)?'number':'keyword',text});end=m.index+text.length;}if(end<source.length)out.push({kind:'plain',text:source.slice(end)});return out;}
