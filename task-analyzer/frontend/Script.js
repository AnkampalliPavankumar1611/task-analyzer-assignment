function analyze(){
    let input=document.getElementById("input").value
    fetch("http://127.0.0.1:8000/api/tasks/analyze/",{
        method:"POST",
        headers:{
            "Content-type":"appication/json"
        },
        body:JSON.stringify({
            task:JSON.parse(input)
        })
        .then(res=>res.json())
        .then(data=>display(data.tasks))
    })
}

function display(task){
    let div =document.getElementById("output");
    div.innerHTML=""
    tasks.forEach(t => {
        let card=document.createElement("div");
        card.className="card"
        if (t.score>80){
            card.classList.add("high");
        }
        card.innerHTML=`
        <h3>${t.title}</h>
        <p> Due: ${t.due_date}</p>
        <p> Impantace: ${t.impartance}</p>
        <p> Hours: ${t.estimated_hours}</p>
        <b>Score :${t.score}</b>
        `
        div.appendChild(card)
    });
}