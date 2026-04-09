function askVoice(){

let file=document.getElementById("voiceFile").files[0];

let question=document.getElementById("voiceQuestion").value;

let formData=new FormData();

formData.append("voice",file);

formData.append("question",question);

fetch("/voice-process",{
method:"POST",
body:formData
})
.then(res=>res.json())
.then(data=>{

document.getElementById("voiceResult").innerText=data.reply;

})

}