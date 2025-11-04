const backend = "http://127.0.0.1:5000";

async function login() {
  const aadhar = document.getElementById("aadhar").value;
  const phone = document.getElementById("phone").value;

  const res = await fetch(`${backend}/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ aadhar, phone }),
  });

  const data = await res.json();
  document.getElementById("login-message").innerText = data.message;

  if (data.status === "success") {
    localStorage.setItem("user_id", aadhar);
    window.location.href = "dashboard.html";
  }
}

async function makeTransaction() {
  const merchant_url = document.getElementById("merchant").value;
  const amount = document.getElementById("amount").value;
  const user_id = localStorage.getItem("user_id");

  const res = await fetch(`${backend}/transaction`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ merchant_url, amount, user_id }),
  });

  const data = await res.json();
  document.getElementById("txn-status").innerText = data.message;
}

window.onload = async function() {
  if (window.location.pathname.includes("dashboard.html")) {
    const res = await fetch(`${backend}/travel`);
    const travel = await res.json();
    const travelList = document.getElementById("travel-list");

    for (let key in travel) {
      travelList.innerHTML += `<li><b>${key}</b>: ${travel[key].join(", ")}</li>`;
    }
  }
};
