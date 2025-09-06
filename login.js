document.querySelector("form").addEventListener("submit", function(event) {
    event.preventDefault();

    const passwordInput = document.querySelector("input[type='password']").value;
    console.log("Entered password:", passwordInput); 

    if (passwordInput === "1122334455") {
        console.log("Password correct. Redirecting...");
        window.location.href = "incubator.html";
    } else {
        console.log("Incorrect password");
        alert("Incorrect password. Please try again.");
    }
});
