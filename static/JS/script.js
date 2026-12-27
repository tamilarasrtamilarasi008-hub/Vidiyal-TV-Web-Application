document.addEventListener("DOMContentLoaded", function () {

    // ================================
    // MOBILE MENU
    // ================================

    const menuButton = document.getElementById("menuButton");
    const mainNav = document.getElementById("mainNav");

    if (menuButton && mainNav) {

        menuButton.addEventListener("click", function () {

            mainNav.classList.toggle("show");

        });

    }


    // ================================
    // CLOSE MOBILE MENU AFTER CLICK
    // ================================

    const navLinks = document.querySelectorAll(
        ".main-nav a"
    );

    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            if (mainNav) {
                mainNav.classList.remove("show");
            }

        });

    });


    // ================================
    // SCROLL EFFECT
    // ================================

    window.addEventListener("scroll", function () {

        const header = document.querySelector(
            ".main-header"
        );

        if (header) {

            if (window.scrollY > 50) {

                header.style.boxShadow =
                    "0 4px 15px rgba(0,0,0,0.15)";

            } else {

                header.style.boxShadow =
                    "0 2px 12px rgba(0,0,0,0.10)";

            }

        }

    });

});