const API_URL = "/api/air-quality";

fetch(API_URL)
  .then(response => response.json())
  .then(data => {
    const tableBody = document.querySelector("#aq-table tbody");

    data.forEach(row => {
      const tr = document.createElement("tr");

      tr.innerHTML = `
        <td>${row.city}</td>
        <td>${row.country}</td>
        <td>${row.aqi}</td>
        <td>${row.pm25 ?? "-"}</td>
        <td>${row.pm10 ?? "-"}</td>
        <td>${row.recorded_at}</td>
      `;

      tableBody.appendChild(tr);
    });
  })
  .catch(err => console.error("API Error:", err));
