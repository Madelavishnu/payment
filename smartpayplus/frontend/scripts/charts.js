const ctx = document.getElementById("chart");

const chart = new Chart(ctx, {
  type: "doughnut",
  data: {
    labels: ["Food", "Travel", "Shopping", "Bills", "Other"],
    datasets: [{
      data: [10, 20, 15, 5, 8],
      backgroundColor: ["#FF6384", "#36A2EB", "#FFCE56", "#81C784", "#BA68C8"]
    }]
  }
});
