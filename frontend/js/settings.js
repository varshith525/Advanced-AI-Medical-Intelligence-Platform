const API = "http://127.0.0.1:8000/";

async function checkBackend() {

    const status = document.getElementById("backendStatus");

    try {

        const response = await fetch(API);

        if (response.ok) {

            status.innerHTML = "🟢 Backend Online";

            status.style.color = "green";

        }

        else {

            status.innerHTML = "🔴 Backend Offline";

            status.style.color = "red";

        }

    }

    catch {

        status.innerHTML = "🔴 Backend Offline";

        status.style.color = "red";

    }

}

checkBackend();

setInterval(checkBackend, 10000);