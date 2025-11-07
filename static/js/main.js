document.addEventListener('DOMContentLoaded', function() {
    const navbar = document.getElementById('navbar');
    const toggle = document.querySelector('.mobile-nav-toggle');
   
    // Toggle mobile navigation menu
    toggle.addEventListener('click', function() {
       navbar.querySelector('ul').classList.toggle('active');
    });
   
    // Close mobile navigation menu when a link is clicked
    const navLinks = navbar.querySelectorAll('a.nav-link');
    navLinks.forEach(function(link) {
       link.addEventListener('click', function() {
         navbar.querySelector('ul').classList.remove('active');
       });
    });
   });
   