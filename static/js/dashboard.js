/* ==========================================
   SMART RETAIL SALES ANALYTICS
   dashboard.js
========================================== */

// ===============================
// Animated Counters
// ===============================

function animateCounter(id, target, prefix = "", suffix = "") {

    const element = document.getElementById(id);

    if (!element) return;

    let current = 0;

    const increment = Math.max(1, Math.ceil(target / 100));

    const timer = setInterval(() => {

        current += increment;

        if (current >= target) {

            current = target;

            clearInterval(timer);

        }

        element.innerHTML =
            prefix +
            current.toLocaleString() +
            suffix;

    }, 20);

}

animateCounter("salesCounter", 48592, "$");
animateCounter("ordersCounter", 1856);
animateCounter("customersCounter", 2345);
animateCounter("revenueCounter", 26, "$");


// ===============================
// Live Date & Time
// ===============================

function updateClock() {

    const now = new Date();

    const dateOptions = {
        weekday: "long",
        year: "numeric",
        month: "long",
        day: "numeric"
    };

    const timeOptions = {
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit"
    };

    const dateElement = document.getElementById("currentDate");
    const timeElement = document.getElementById("currentTime");

    if (dateElement)
        dateElement.innerHTML =
            now.toLocaleDateString("en-US", dateOptions);

    if (timeElement)
        timeElement.innerHTML =
            now.toLocaleTimeString("en-US", timeOptions);

}

updateClock();

setInterval(updateClock, 1000);


// ===============================
// Theme Toggle
// ===============================

const themeToggle =
    document.getElementById("themeToggle");

if (themeToggle) {

    themeToggle.addEventListener("click", () => {

        document.body.classList.toggle("light");

        const icon = themeToggle.querySelector("i");

        if (document.body.classList.contains("light")) {

            icon.classList.remove("fa-moon");

            icon.classList.add("fa-sun");

        } else {

            icon.classList.remove("fa-sun");

            icon.classList.add("fa-moon");

        }

    });

}


// ===============================
// Sales Chart
// ===============================

const salesCanvas =
    document.getElementById("salesChart");

if (salesCanvas) {

    new Chart(salesCanvas, {

        type: "line",

        data: {

            labels: [

                "Jan",
                "Feb",
                "Mar",
                "Apr",
                "May",
                "Jun",
                "Jul",
                "Aug"

            ],

            datasets: [{

                label: "Sales",

                data: [

                    12000,
                    14500,
                    17000,
                    21000,
                    24500,
                    28000,
                    31000,
                    36000

                ],

                borderColor: "#3b82f6",

                backgroundColor: "rgba(59,130,246,.2)",

                borderWidth: 3,

                fill: true,

                tension: .4

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {

                    labels: {

                        color: "#ffffff"

                    }

                }

            },

            scales: {

                x: {

                    ticks: {

                        color: "#ffffff"

                    }

                },

                y: {

                    ticks: {

                        color: "#ffffff"

                    }

                }

            }

        }

    });

}


// ===============================
// Revenue Chart
// ===============================

const categoryCanvas =
    document.getElementById("categoryChart");

if (categoryCanvas) {

    new Chart(categoryCanvas, {

        type: "doughnut",

        data: {

            labels: [

                "Electronics",

                "Fashion",

                "Groceries",

                "Sports"

            ],

            datasets: [{

                data: [

                    35,
                    25,
                    20,
                    20

                ],

                backgroundColor: [

                    "#3b82f6",
                    "#10b981",
                    "#f59e0b",
                    "#ef4444"

                ]

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {

                    position: "bottom",

                    labels: {

                        color: "#ffffff"

                    }

                }

            }

        }

    });

}


// ===============================
// Notification Animation
// ===============================

const bell =
    document.querySelector(".fa-bell");

if (bell) {

    setInterval(() => {

        bell.classList.add("fa-shake");

        setTimeout(() => {

            bell.classList.remove("fa-shake");

        }, 1200);

    }, 10000);

}


// ===============================
// Page Loaded
// ===============================

window.addEventListener("load", () => {

    console.log("Smart Retail Dashboard Loaded Successfully");

});