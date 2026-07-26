const API = "http://127.0.0.1:8000/analytics";

async function loadAnalytics() {

    const response = await fetch(API);

    const data = await response.json();

    document.getElementById("totalScans").innerHTML =
        data.total_scans;

    document.getElementById("normalCases").innerHTML =
        data.normal_cases;

    document.getElementById("pneumoniaCases").innerHTML =
        data.pneumonia_cases;

    document.getElementById("averageConfidence").innerHTML =
        data.average_confidence + "%";

    new Chart(document.getElementById("pieChart"), {

        type: "doughnut",

        data: {

            labels: ["Normal", "Pneumonia"],

            datasets: [

                {

                    data: [

                        data.normal_cases,

                        data.pneumonia_cases

                    ],

                    backgroundColor: [

                        "#10b981",

                        "#ef4444"

                    ]

                }

            ]

        }

    });

    new Chart(document.getElementById("barChart"), {

        type: "bar",

        data: {

            labels: [

                "Total",

                "Normal",

                "Pneumonia"

            ],

            datasets: [

                {

                    label: "Scans",

                    data: [

                        data.total_scans,

                        data.normal_cases,

                        data.pneumonia_cases

                    ],

                    backgroundColor: [

                        "#2563eb",

                        "#10b981",

                        "#ef4444"

                    ]

                }

            ]

        }

    });

}

loadAnalytics();