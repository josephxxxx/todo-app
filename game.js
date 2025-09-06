const jump = document.getElementById("jumper");
const ball = document.getElementById("baller");
jump.addEventListener("click", function(){
    ball.classList.add("balljump");
    setTimeout(() => {
        ball.classList.remove("balljump");
    }, 1000);
})