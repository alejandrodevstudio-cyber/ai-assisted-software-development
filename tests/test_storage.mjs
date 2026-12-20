import test from 'node:test';import assert from 'node:assert/strict';import {readState,saveState,STORAGE_KEY} from '../demo/storage.mjs';
const memory=()=>{const m=new Map();return {getItem:k=>m.get(k),setItem:(k,v)=>m.set(k,v)}};
test('empty state',()=>assert.deepEqual(readState(memory()),{favorites:[],progress:{}}));
test('round trip',()=>{const s=memory();assert.equal(saveState(s,new Set(['p1']),new Map([['w1',new Set([1,2])]])),true);assert.deepEqual(readState(s),{favorites:['p1'],progress:{w1:[1,2]}})});
test('malformed storage',()=>{const s=memory();s.setItem(STORAGE_KEY,'{');assert.deepEqual(readState(s),{favorites:[],progress:{}})});
test('invalid entries',()=>{const s=memory();s.setItem(STORAGE_KEY,JSON.stringify({favorites:['a','a',2],progress:{w:[1,1,-1,true,2.5],bad:5}}));assert.deepEqual(readState(s),{favorites:['a'],progress:{w:[1]}})});
test('unavailable storage',()=>{assert.equal(saveState(undefined,new Set(),new Map()),false);assert.deepEqual(readState(undefined),{favorites:[],progress:{}})});
test('reset persists',()=>{const s=memory();saveState(s,new Set(['p']),new Map([['w',new Set([1])]]));saveState(s,new Set(),new Map([['w',new Set()]]));assert.deepEqual(readState(s),{favorites:[],progress:{w:[]}})});
