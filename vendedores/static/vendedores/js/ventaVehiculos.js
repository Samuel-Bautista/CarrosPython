const inputVehiculo = document.getElementById("buscar-vehiculo");

function bloquearCampos() {
  document.getElementById("nombre_1").disabled = true;
  document.getElementById("apellido_1").disabled = true;
  document.getElementById("correo").disabled = true;
  document.getElementById("telefono").disabled = true;
}

inputVehiculo.addEventListener("input", async function () {
    let q = this.value;

    if (q.length < 2) return;

    let res = await fetch(`/buscar-vehiculos/?q=${q}`);
    let data = await res.json();

    let lista = document.getElementById("resultados-vehiculos");
    lista.innerHTML = "";

    data.forEach(v => {
        let li = document.createElement("li");
        li.textContent = `${v.placa} - ${v.marca} ${v.modelo} - ${v.color}`;

        li.onclick = () => {
            document.getElementById("buscar-vehiculo").value = v.placa;
            document.getElementById("vehiculo_id").value = v.id;

            document.getElementById("resultados-vehiculos").innerHTML = "";

            document.getElementById("vehiculo-seleccionado").innerHTML = `
                <div class="vehiculo-preview-card">
                    <img src="${v.imagen}" class="vehiculo-img">

                    <div>
                        <p><strong>${v.marca} ${v.modelo}</strong></p>
                        <p>Año: ${v.anio}</p>
                        <p>Placa: ${v.placa}</p>
                        <p>Color: ${v.color}</p>
                    </div>
                </div>
            `;
        };

        lista.appendChild(li);
    });
});