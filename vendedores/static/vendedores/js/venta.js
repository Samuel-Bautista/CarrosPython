const input = document.getElementById("buscar-cliente");
const resultados = document.getElementById("resultados-clientes");

function bloquearCampos() {
  document.getElementById("nombre_1").disabled = true;
  document.getElementById("apellido_1").disabled = true;
  document.getElementById("correo").disabled = true;
  document.getElementById("telefono").disabled = true;
}

input.addEventListener("keyup", async function () {

  const q = this.value;

  if (q.length < 1) {
    resultados.innerHTML = "";
    return;
  }

  const res = await fetch(`/buscar-clientes/?q=${q}`);
  const data = await res.json();

  resultados.innerHTML = "";

  data.forEach(c => {
    const li = document.createElement("li");
    li.textContent = `${c.nombre_1} ${c.apellido_1} - ${c.telefono}`;

    li.addEventListener("click", () => {

      document.getElementById("nombre_1").value = c.nombre_1;
      document.getElementById("apellido_1").value = c.apellido_1;
      document.getElementById("correo").value = c.correo;
      document.getElementById("telefono").value = c.telefono;
      bloquearCampos();
      input.value = c.telefono;
      resultados.innerHTML = "";
    });

    resultados.appendChild(li);
  });

});