function showMessage(){document.getElementById("msg").innerText="Welcome!";}
function openModal(src){let m=document.getElementById("modal");m.style.display="block";document.getElementById("modalImg").src=src;}
function closeModal(){document.getElementById("modal").style.display="none";}
function validate(){let n=document.getElementById("name").value;if(n===""){alert("Enter name");return false;}return true;}
function toggleTheme(){document.body.classList.toggle("light-mode");}

function searchAttractions(){
let input=document.getElementById("search").value.toLowerCase();
document.querySelectorAll(".card").forEach(c=>{
c.style.display=c.innerText.toLowerCase().includes(input)?"block":"none";
});
}

function filterGallery(cat){
document.querySelectorAll(".grid img").forEach(img=>{
img.style.display=(cat==="all"||img.dataset.category===cat)?"block":"none";
});
}

const observer=new IntersectionObserver(entries=>{
entries.forEach(e=>{if(e.isIntersecting)e.target.classList.add("show");});
});
document.querySelectorAll(".fade").forEach(el=>observer.observe(el));
