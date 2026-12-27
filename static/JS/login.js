// =====================================
// USER LOGIN VALIDATION
// =====================================

function validateUserLogin() {

    const email = document.getElementById("email").value.trim();

    const password = document.getElementById("password").value.trim();


    if (email === "") {

        alert("Please enter your email.");

        return false;
    }


    if (password === "") {

        alert("Please enter your password.");

        return false;
    }


    if (!email.includes("@")) {

        alert("Please enter a valid email address.");

        return false;
    }


    return true;
}



// =====================================
// ADMIN LOGIN VALIDATION
// =====================================

function validateAdminLogin() {

    const username =
        document.getElementById("username").value.trim();

    const password =
        document.getElementById("admin-password").value.trim();


    if (username === "") {

        alert("Please enter admin username.");

        return false;
    }


    if (password === "") {

        alert("Please enter admin password.");

        return false;
    }


    return true;
}