function analyzeImage(){

let file=document.getElementById("imageFile").files[0];

let question=document.getElementById("question").value;

let formData=new FormData();

formData.append("image",file);

formData.append("question",question);

fetch("/image-analyze",{
method:"POST",
body:formData
})
.then(res=>res.json())
.then(data=>{

document.getElementById("imageResult").innerText=data.reply;

})

}