export function distribution(t){
  const weights=[.7,.15,.1,.05].map(p=>Math.exp(Math.log(p)/t))
  const total=weights.reduce((a,b)=>a+b)
  return weights.map(w=>w/total)
}
export function retrieve(k){
  const docs=[
    ['Ticket 87','Bluetooth drops after update 4.2',.94],
    ['Release 4.3','Fixes the 4.2 pairing regression',.87],
    ['Manual','How to pair a new phone',.51]
  ]
  const hits=docs.slice(0,k)
  return {docs,hits,supported:hits.some(([id])=>id==='Release 4.3')}
}
export function schedule(parallel,fail){
  let end=0
  const jobs=['Tickets','Release notes','Diagnostics'].map((name,i)=>{
    const start=parallel?0:end
    const duration=[3,4,2][i]
    end=start+duration
    return {name,start,duration,failed:fail&&i===1,tokens:[420,600,380][i]}
  })
  return {jobs,seconds:Math.max(...jobs.map(j=>j.start+j.duration))+1,
    tokens:jobs.reduce((s,j)=>s+j.tokens,200),complete:!jobs.some(j=>j.failed)}
}
