document.addEventListener("DOMContentLoaded", () => {

    const contenedor = document.getElementById("contenedor-imagenes");

    function crearInput() {

        const input = document.createElement("input");

        input.type = "url";
        input.name = "imagenes[]";
        input.placeholder = "https://ejemplo.com/imagen.jpg";
        input.classList.add("input-imagen");

        contenedor.appendChild(input);
    }

    contenedor.addEventListener("input", (e) => {

        if (!e.target.classList.contains("input-imagen")) return;

        const inputs = contenedor.querySelectorAll(".input-imagen");
        const ultimo = inputs[inputs.length - 1];

        if (ultimo.value.trim() !== "") {
            crearInput();
        }

        inputs.forEach((input, index) => {
            const esUltimo = index === inputs.length - 1;

            if (!esUltimo && input.value.trim() === "") {
                input.remove();
            }

        });

    });

});