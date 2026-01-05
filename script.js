function convertTemp(){
    let value = document.getElementById("tempValue").value;
    let unit = document.getElementById("unit").value;
    let status = document.getElementById("status");

    if(value === ""){
        status.innerHTML = "⚠ Please Enter Temperature!";
        return;
    }

    status.innerHTML = "⏳ Converting...";

    fetch("/convert", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({value:value, unit:unit})
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("celsius").innerText = data.celsius + " °C";
        document.getElementById("fahrenheit").innerText = data.fahrenheit + " °F";
        document.getElementById("kelvin").innerText = data.kelvin + " K";
        status.innerHTML = "✔ Conversion Successful!";
    })
}
