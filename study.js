const lessons = EXERCISES_HERE
const projects = PROJECTS_HERE
const modes = [...document.querySelectorAll('#study .modes button')]
const panels = [...document.querySelectorAll('#study .mode-panel')]
const slider = document.querySelector('#adjust')
let selected = 0, lastLesson = -1, flowTimer

function showMode(mode) {
  selected = mode
  modes.forEach((button,i) => button.setAttribute('aria-pressed',i === mode))
  panels.forEach((panel,i) => panel.hidden = i !== mode)
  $('#studyLabel').textContent = mode === 1 ? 'Lesson ' + (index+1) + ' · offline exercise' :
    'Phase ' + (Math.floor(index/15)+1) + ' · ' + chapters[Math.floor(index/15)][0]
}
modes.forEach((button,i) => button.onclick = () => showMode(i))

function drawBars(){
  const [max,bars,caption] = experiment(Math.floor(index/15),Number(slider.value))
  $('#reading').textContent = slider.value
  $('#takeaway').textContent = caption
  bars.forEach(([label,value],i)=>{
    const line = $('#bars').children[i]
    line.firstChild.textContent = label
    line.children[1].firstChild.style.width = 100*value/max+'%'
    line.lastChild.textContent = value
  })
}
slider.oninput = drawBars

function updateStudy(){
  stopFlow()
  $('#study').hidden = hidden
  if (lastLesson === index) return
  lastLesson = index
  const phase = Math.floor(index/15)
  const {title, folder, questions} = projects[phase]
  const [dimension,min,max,value,step] = controls[phase]
  $('#experimentTitle').textContent = title
  $('#projectLink').href = 'https://github.com/musaceylan/zero-to-agent/tree/main/projects/'+folder+'/'
  $('#projectLink').textContent = 'Build the phase project ↗'
  $('#dimension').textContent = dimension
  Object.assign(slider,{min,max,step,value})
  $('#bars').replaceChildren()
  for (const bar of experiment(phase,value)[1]){
    const row = document.createElement('div')
    row.className = 'bar'
    row.innerHTML = '<span></span><div class="track"><div></div></div><span></span>'
    $('#bars').append(row)
  }
  drawBars()
  const [code,result,exercise] = lessons[index]
  $('#source').textContent = code
  $('#expected').textContent = result
  $('#exercise').textContent = exercise
  $('#study details').open = false
  $('#questions').replaceChildren()
  for(const [question,answer] of questions){
    const box=document.createElement('details')
    const summary=document.createElement('summary')
    const p=document.createElement('p')
    summary.textContent=question
    p.textContent=answer
    box.append(summary,p)
    $('#questions').append(box)
  }
  showMode(selected)
}

function stopFlow(){
  clearInterval(flowTimer)
  flowTimer=null
  $('#flow').classList.remove('playing')
  for(const node of $('#flow').children)node.classList.remove('active')
  $('#animate').textContent='Play steps'
}
$('#animate').onclick=()=>{
  if(flowTimer)return stopFlow()
  const nodes=[...document.querySelectorAll('#flow div')]
  let step=0
  $('#flow').classList.add('playing')
  $('#animate').textContent='Stop'
  function advance(){
    if(step===nodes.length)return stopFlow()
    nodes.forEach((node,i)=>node.classList.toggle('active',i===step))
    step++
  }
  advance()
  flowTimer=setInterval(advance,1500)
}
