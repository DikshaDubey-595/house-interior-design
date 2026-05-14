
window.addEventListener('scroll',function(){
let navbar= document.querySelector('.navbar');
if (window.scrollY > 20){
    navbar.classList.add('scrolled')
}else{
    navbar.classList.remove('scrolled')
}
})

let burger = document.querySelector('.burger')
let nav = document.querySelector('.nav')
let navbarItems = document.querySelector('.navbar-items')

burger.addEventListener('click', () => {
    navbarItems.classList.toggle('h-class')
    nav.classList.toggle('v-class')
})

/* FAQ TOGGLE */

const faqBoxes = document.querySelectorAll(".faq-box");

faqBoxes.forEach(box => {

    const btn = box.querySelector(".faq-question");

    btn.addEventListener("click", () => {

        box.classList.toggle("active");

    });


});


document.querySelectorAll(".faq-question").forEach(item => {
    item.addEventListener("click", () => {

        let parent = item.parentElement;

        parent.classList.toggle("active");

    });
});


function toggleBlog(id){
    document.getElementById(id).classList.toggle("show");
}








