(function () {
  "use strict";
  const storageKey="model-fieldnotes-progress-v1";
  const themeKey="model-fieldnotes-theme";
  const topicCount=34;
  function getProgress(){try{return JSON.parse(localStorage.getItem(storageKey)||"[]").filter(Number.isInteger)}catch(_){return[]}}
  function saveProgress(progress){localStorage.setItem(storageKey,JSON.stringify(progress))}
  function updateProgress(){
    const progress=getProgress();
    document.querySelectorAll("[data-progress-topic]").forEach(button=>{
      const topic=Number(button.dataset.progressTopic),complete=progress.includes(topic);
      button.setAttribute("aria-pressed",String(complete));
      if(button.classList.contains("complete-button")) button.querySelector("span").textContent=complete?"✓":"";
    });
    const count=progress.length,countEl=document.getElementById("progress-count"),fill=document.getElementById("progress-fill"),track=document.querySelector(".progress-track");
    if(countEl)countEl.textContent=`${count} / ${topicCount}`;
    if(fill)fill.style.width=`${count/topicCount*100}%`;
    if(track)track.setAttribute("aria-valuenow",String(count));
  }
  document.querySelectorAll("[data-progress-topic]").forEach(button=>button.addEventListener("click",()=>{
    const topic=Number(button.dataset.progressTopic),progress=getProgress();
    saveProgress(progress.includes(topic)?progress.filter(item=>item!==topic):[...progress,topic].sort((a,b)=>a-b));
    updateProgress();
  }));
  if(localStorage.getItem(themeKey)==="dark")document.body.classList.add("dark");
  const themeToggle=document.querySelector(".theme-toggle");
  if(themeToggle){
    const updateThemeLabel=()=>themeToggle.setAttribute("aria-label",document.body.classList.contains("dark")?"Switch to light theme":"Switch to dark theme");
    updateThemeLabel();
    themeToggle.addEventListener("click",()=>{
      const dark=document.body.classList.toggle("dark");
      localStorage.setItem(themeKey,dark?"dark":"light");
      updateThemeLabel();
    });
  }
  const navToggle=document.querySelector(".nav-toggle"),nav=document.querySelector(".primary-nav");
  if(navToggle&&nav)navToggle.addEventListener("click",()=>{
    const open=nav.classList.toggle("is-open");
    navToggle.setAttribute("aria-expanded",String(open));
    navToggle.setAttribute("aria-label",open?"Close navigation":"Open navigation");
  });
  const filter=document.getElementById("topic-filter");
  if(filter)filter.addEventListener("input",()=>{
    const query=filter.value.trim().toLowerCase();
    document.querySelectorAll(".topic-card").forEach(card=>card.classList.toggle("is-hidden",!card.textContent.toLowerCase().includes(query)));
  });
  document.querySelectorAll(".quiz").forEach(quiz=>{
    quiz.addEventListener("submit",event=>{
      event.preventDefault();let score=0,answered=0;
      quiz.querySelectorAll(".quiz-question").forEach(question=>{
        const selected=question.querySelector("input:checked");question.classList.remove("correct","incorrect");
        if(selected){answered++;if(selected.value===question.dataset.answer){score++;question.classList.add("correct")}else question.classList.add("incorrect")}
      });
      const total=quiz.querySelectorAll(".quiz-question").length,result=quiz.querySelector(".quiz-result");
      if(answered<total)result.textContent=`Answer all ${total} questions — ${answered} answered so far.`;
      else{
        result.textContent=`Checkpoint result: ${score} / ${total}.`;
        if(score===total){const topic=Number(quiz.dataset.topic),progress=getProgress();if(!progress.includes(topic))saveProgress([...progress,topic].sort((a,b)=>a-b));updateProgress()}
      }
    });
    quiz.addEventListener("reset",()=>{
      quiz.querySelectorAll(".quiz-question").forEach(question=>question.classList.remove("correct","incorrect"));
      const result=quiz.querySelector(".quiz-result");if(result)result.textContent="";
    });
  });
  const toc=document.querySelector(".toc"),content=document.querySelector(".topic-content");
  if(toc&&content)content.querySelectorAll("h2").forEach(heading=>{
    const link=document.createElement("a");link.href=`#${heading.id}`;link.textContent=heading.textContent;toc.appendChild(link);
  });
  updateProgress();
})();
