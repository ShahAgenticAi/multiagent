function sendMessage(){

let input = document.getElementById("messageInput");
let msg = input.value.trim();

if(!msg) return;

let box = document.getElementById("chatBox");

/* Show user message */
box.innerHTML += `<p><b>You:</b> ${msg}</p>`;

input.value="";
box.scrollTop = box.scrollHeight;

/* Show typing indicator */
document.getElementById("typing").style.display="block";

fetch("/chat",{
method:"POST",
headers:{"Content-Type":"application/json"},
body:JSON.stringify({message:msg})
})
.then(res=>res.json())
.then(data=>{

document.getElementById("typing").style.display="none";

let reply=data.reply;

/* Create bot message element */
let botMsg=document.createElement("p");
botMsg.innerHTML="<b>Bot:</b> ";
box.appendChild(botMsg);

let i=0;

let interval=setInterval(()=>{

botMsg.innerHTML = `<b>Bot:</b> ` + reply.substring(0,i+1);

box.scrollTop = box.scrollHeight;

i++;

if(i>=reply.length){
clearInterval(interval);
}

},20);

})

.catch(err=>{
document.getElementById("typing").style.display="none";
box.innerHTML+=`<p><b>Bot:</b> Server error.</p>`;
});

}