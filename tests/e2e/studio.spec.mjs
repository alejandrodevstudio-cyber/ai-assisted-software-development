import { test, expect } from '@playwright/test';
import { readFile } from 'node:fs/promises';

const view = page => page.locator('#view');
async function open(page, name, heading = name) {
  await page.getByRole('navigation', { name: 'Workspaces' }).getByRole('button', { name, exact: true }).click();
  await expect(view(page).getByRole('heading', { name: heading, exact: true })).toBeVisible();
}

test.beforeEach(async ({ page }) => {
  await page.goto('/demo/');
  await expect(view(page).getByRole('heading', { name: 'Engineering overview' })).toBeVisible();
});

test('startup and all eleven navigation destinations', async ({ page }) => {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.reload();
  await expect(view(page).getByRole('heading', { name: 'Engineering overview' })).toBeVisible();
  for (const [name, heading] of [['Prompt Library'], ['Prompt Builder'], ['Workflows','Engineering Workflows'], ['Templates','Document Templates'], ['Code Review','Code Review Lab'], ['Security','Security & Privacy'], ['Case Studies','Practical Case Studies'], ['Documentation'], ['Global Search'], ['User Guide'], ['Overview','Engineering overview']]) {
    await open(page, name, heading || name);
  }
  expect(errors).toEqual([]);
});

test('library pagination and filtering', async ({ page }) => {
  await open(page,'Prompt Library');
  await expect(view(page).getByText('60 prompts found')).toBeVisible();
  await expect(view(page).getByRole('button',{name:'Use in builder'})).toHaveCount(12);
  await page.getByRole('button',{name:'Next',exact:true}).click();
  await expect(view(page).getByText('Page 2 / 5')).toBeVisible();
  await page.getByLabel('Search prompts').fill('Define scope');
  await expect(view(page).getByRole('heading',{name:'Define scope',exact:true})).toBeVisible();
  await expect(view(page).getByText('Page 1 / 1')).toBeVisible();
});

test('favorites survive reload and can be removed', async ({ page }) => {
  await open(page,'Prompt Library');
  await view(page).getByRole('button',{name:'Save favorite'}).first().click();
  await page.reload();
  await open(page,'Prompt Library');
  await page.getByLabel('Show',{exact:true}).selectOption('favorites');
  await expect(view(page).getByText('1 prompts found')).toBeVisible();
  await view(page).getByRole('button',{name:'Remove favorite'}).click();
  await expect(view(page).getByText('0 prompts found')).toBeVisible();
});

test('builder validates goal and previews text', async ({ page }) => {
  await open(page,'Prompt Builder');
  await expect(page.getByRole('button',{name:'Download Markdown'})).toBeDisabled();
  await page.getByLabel('Development goal').fill('Validate synthetic inventory records');
  await expect(view(page).locator('pre')).toContainText('Validate synthetic inventory records');
  await expect(page.getByRole('button',{name:'Download Markdown'})).toBeEnabled();
});

test('preset and Markdown download contain generated text', async ({ page }) => {
  await open(page,'Prompt Builder');
  await page.getByLabel('Load a synthetic example').selectOption({index:1});
  const goal = await page.getByLabel('Development goal').inputValue();
  expect(goal.length).toBeGreaterThan(0);
  await expect(view(page).locator('pre')).toContainText(goal);
  const pending = page.waitForEvent('download');
  await page.getByRole('button',{name:'Download Markdown'}).click();
  const download = await pending;
  expect(download.suggestedFilename()).toMatch(/\.md$/);
  expect(await readFile(await download.path(),'utf8')).toContain(goal);
});

test('workflow step persists and reset updates dashboard', async ({ page }) => {
  await open(page,'Workflows','Engineering Workflows');
  await view(page).getByRole('checkbox').first().check();
  await page.reload();
  await expect(view(page).getByText(/1\/40 steps marked/)).toBeVisible();
  await open(page,'Workflows','Engineering Workflows');
  await expect(view(page).getByRole('checkbox').first()).toBeChecked();
  await view(page).getByRole('button',{name:'Reset steps'}).first().click();
  await expect(view(page).getByRole('checkbox').first()).not.toBeChecked();
  await open(page,'Overview','Engineering overview');
  await expect(view(page).getByText(/0\/40 steps marked/)).toBeVisible();
});

test('template preview and download', async ({ page }) => {
  await open(page,'Templates','Document Templates');
  await view(page).locator('textarea').first().fill('Synthetic product requirement');
  await expect(view(page).locator('pre')).toContainText('Synthetic product requirement');
  const pending = page.waitForEvent('download');
  await page.getByRole('button',{name:'Download Markdown'}).click();
  const download = await pending;
  expect(await readFile(await download.path(),'utf8')).toContain('Synthetic product requirement');
});

test('search SQL and open security result', async ({ page }) => {
  await open(page,'Global Search');
  await page.getByLabel('Search all resources').fill('SQL');
  await page.getByLabel('Resource type').selectOption('quality');
  await expect(view(page).getByRole('button',{name:'Open Security'})).toBeVisible();
  await view(page).getByRole('button',{name:'Open Security'}).click();
  await expect(view(page).getByRole('heading',{name:'Security & Privacy'})).toBeVisible();
});

test('code tokens and documentation viewer', async ({ page }) => {
  await open(page,'Code Review','Code Review Lab');
  await expect(view(page).locator('.syntax-keyword').first()).toBeVisible();
  await expect(view(page).getByRole('button',{name:'Copy code'}).first()).toBeEnabled();
  await open(page,'Documentation');
  await page.getByRole('button',{name:'Architecture',exact:true}).click();
  await expect(view(page).locator('pre').first()).toContainText(/architecture/i);
  await expect(view(page).locator('pre').first()).not.toContainText('Unable to load');
});

test('user input stays literal text rather than markup', async ({ page }) => {
  await open(page,'Prompt Builder');
  const input = '<img src=x onerror="window.__studioTest=true">';
  await page.getByLabel('Development goal').fill(input);
  await expect(view(page).locator('pre')).toContainText(input);
  await expect(view(page).locator('pre img')).toHaveCount(0);
  expect(await page.evaluate(()=>window.__studioTest)).toBeUndefined();
});

test('mobile layout and keyboard navigation', async ({ page }) => {
  await page.setViewportSize({width:390,height:844});
  for (const [name,heading] of [['Prompt Builder'],['Workflows','Engineering Workflows'],['Overview','Engineering overview']]) {
    await open(page,name,heading||name);
    expect(await page.evaluate(()=>document.documentElement.scrollWidth <= window.innerWidth+1)).toBe(true);
  }
  await page.getByRole('navigation').getByRole('button',{name:'Prompt Library',exact:true}).focus();
  await page.keyboard.press('Enter');
  await expect(view(page).getByRole('heading',{name:'Prompt Library'})).toBeFocused();
});

test('catalogue failure shows explicit error', async ({ page }) => {
  await page.route('**/prompts/catalog.json', route=>route.fulfill({status:503,body:'Unavailable'}));
  await page.reload();
  await expect(view(page).getByRole('heading',{name:'Unable to load studio'})).toBeVisible();
  await expect(view(page)).toContainText('prompts/catalog.json (503)');
});
