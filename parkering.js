function registrer() {
    let plate = document.getElementById("plate").value;

    if (plate === "") {
        document.getElementById("melding").innerText = "Du må skrive inn skiltnummer!";
        return;
    }

    let tid = new Date().toLocaleString();

    let rad = "<tr><td>" + plate + "</td><td>" + tid + "</td></tr>";

    document.getElementById("liste").innerHTML += rad;

    document.getElementById("melding").innerText = "Parkering registrert!";
    document.getElementById("plate").value = "";
}

function hello() {
    alert("Hello world");
}