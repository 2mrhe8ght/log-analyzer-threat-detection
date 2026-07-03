const searchInput = document.getElementById("searchInput");
const statusFilter = document.getElementById("statusFilter");

function filterLogs(){

    const search = searchInput.value.toLowerCase();
    const filter = statusFilter.value;

    const rows = document.querySelectorAll("#logTable tr");

    rows.forEach(row => {

        const text = row.innerText.toLowerCase();

        const success = text.includes("success");
        const failed = text.includes("failed");

        let show = text.includes(search);

        if(filter === "success")
            show = show && success;

        if(filter === "failed")
            show = show && failed;

        row.style.display = show ? "" : "none";

    });

}

searchInput.addEventListener("keyup", filterLogs);
statusFilter.addEventListener("change", filterLogs);

// Chart

const chartCanvas = document.getElementById("loginChart");

if (chartCanvas) {

    new Chart(chartCanvas, {

        type: "bar",

        data: {

            labels: ["Successful", "Failed"],

            datasets:[{

                label:"Logins",

                data:[

                    Number(chartCanvas.dataset.success),

                    Number(chartCanvas.dataset.failed)

                ],

                backgroundColor:[

                    "#22C55E",

                    "#EF4444"

                ],

                borderRadius:8

            }]

        },

        options: {

            responsive: true,

            plugins: {

                legend: {

                    display: false

                }

            },

            scales: {

                y: {

                    beginAtZero: true

                }

            }

        }

    });

}

