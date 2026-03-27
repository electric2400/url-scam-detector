document.getElementById("check").addEventListener("click", async () => {
  const url = document.getElementById("url").value;

  const response = await fetch(`http://127.0.0.1:8000/predict?url=${url}`);
  const data = await response.json();

  document.getElementById("result").innerText =
    `Risk: ${data.risk}`;
});