import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
const sections = [
  ['Overview','Engineering overview'], ['Prompt Library','Prompt Library'],
  ['Prompt Builder','Prompt Builder'], ['Workflows','Engineering Workflows'],
  ['Templates','Document Templates'], ['Code Review','Code Review Lab'],
  ['Security','Security & Privacy'], ['Case Studies','Practical Case Studies'],
  ['Documentation','Documentation'], ['Global Search','Global Search'], ['User Guide','User Guide']
];
for (const [name, heading] of sections) {
  test(`accessibility: ${name}`, async ({page}, testInfo) => {
    await page.goto('/demo/');
    await expect(page.locator('#view').getByRole('heading', {name:'Engineering overview',exact:true})).toBeVisible();
    await page.getByRole('navigation',{name:'Workspaces'}).getByRole('button',{name,exact:true}).click();
    await expect(page.locator('#view').getByRole('heading',{name:heading,exact:true})).toBeVisible();
    const result = await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa']).analyze();
    await testInfo.attach('axe-results.json',{body:JSON.stringify(result,null,2),contentType:'application/json'});
    const violations = result.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}));
    expect(violations, JSON.stringify(violations,null,2)).toEqual([]);
  });
}
