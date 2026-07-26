const API = "http://127.0.0.1:8000/history";

const table = document.getElementById("historyTable");

async function loadHistory() {

    try {

        const response = await fetch(API);

        const history = await response.json();

        table.innerHTML = "";

        history.forEach(item => {

            table.innerHTML += `

            <tr>

                <td>${item.id}</td>

                <td>${item.filename}</td>

                <td>${item.prediction}</td>

                <td>${item.confidence}%</td>

                <td>${item.created_at}</td>

            </tr>

            `;

        });

    }

    catch (error) {

        console.error(error);

    }

}

loadHistory();

// Search

const search = document.getElementById("historySearch");

search.addEventListener("keyup", () => {

    const value = search.value.toLowerCase();

    const rows = table.querySelectorAll("tr");

    rows.forEach(row => {

        row.style.display = row.innerText
            .toLowerCase()
            .includes(value)
            ? ""
            : "none";

    });

});

// Auto Refresh Every 30 Seconds

setInterval(loadHistory, 30000);