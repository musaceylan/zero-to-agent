import test from 'node:test'
import assert from 'node:assert/strict'
import {distribution, retrieve, schedule} from './models.mjs'

test('temperature changes concentration while preserving probability mass',()=>{
 for(const t of [.2,1,2])assert.ok(Math.abs(distribution(t).reduce((a,b)=>a+b)-1)<1e-10)
 assert.ok(distribution(.2)[0]>distribution(2)[0])
 assert.ok(Math.abs(distribution(1)[0]-.7)<1e-8)
})
test('retrieval needs the second document to establish the fix',()=>{
 assert.equal(retrieve(1).supported,false)
 assert.equal(retrieve(2).supported,true)
 assert.equal(retrieve(3).hits.length,3)
})
test('independent calls can overlap without changing token usage',()=>{
 const a=schedule(false,false), b=schedule(true,false)
 assert.equal(a.seconds,10)
 assert.equal(b.seconds,5)
 assert.equal(a.tokens,b.tokens)
 assert.equal(b.complete,true)
 assert.equal(schedule(true,true).complete,false)
})
