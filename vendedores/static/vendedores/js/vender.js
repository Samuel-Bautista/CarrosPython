const csrftoken = document.querySelector('[name=csrf-token]').content;

document.getElementById("btn-vender").addEventListener("click", async function () {

    const data = {
        nombre_1: document.getElementById("nombre_1").value,
        nombre_2: document.getElementById("nombre_2").value,
        apellido_1: document.getElementById("apellido_1").value,
        apellido_2: document.getElementById("apellido_2").value,
        telefono: document.getElementById("telefono").value,
        correo: document.getElementById("correo").value,
        cedula: document.getElementById("cedula").value,

        vehiculo_id: document.getElementById("vehiculo_id").value,
        precio: document.getElementById("precio").value
    };

    if (!data.vehiculo_id) {
        alert("Debes seleccionar un vehículo");
        return;
    }

    try {
        let res = await fetch("/crear-venta/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": csrftoken
            },
            body: JSON.stringify(data)
        });

        let result = await res.json();

        if (res.ok) {
            alert("Venta realizada correctamente");
            location.reload();
        } else {
            alert(result.error || "Error al vender");
        }

    } catch (error) {
        console.error(error);
        alert("Error de red");
    }
});