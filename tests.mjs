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

import {experiment, controls} from './experiments.mjs'
test('all phase sliders stay inside the displayed scale',()=>{
 assert.equal(controls.length,10)
 controls.forEach(([,low,high,,step],i)=>{
  for(let x=low;x<=high;x+=step){
   const [max,bars,caption]=experiment(i,x)
   assert.ok(caption && bars.every(([,n])=>n>=0 && n<=max))
  }
 })
})
test('budget, scheduling and abstention boundaries',()=>{
 assert.match(experiment(4,4)[2],/Stop/)
 assert.match(experiment(4,5)[2],/4\.3/)
 assert.equal(experiment(6,4)[1][1][1],5)
 assert.equal(experiment(7,2)[1][0][1],6)
 assert.match(experiment(9,1)[2],/Block/)
})
