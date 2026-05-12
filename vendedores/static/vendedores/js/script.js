document.addEventListener("DOMContentLoaded", function () {

  const items = document.querySelectorAll(".solicitud-item");

  const vehiculo = document.getElementById("vehiculo");
  const cliente = document.getElementById("cliente");
  const correo = document.getElementById("correo");
  const telefono = document.getElementById("telefono");
  const fecha = document.getElementById("fecha_solicitud");
  const estado = document.getElementById("estado");
  const comentario = document.getElementById("comentario");

  const panel = document.querySelector(".solicitud-detail");

  let activeItem = null;

  function cargarDatos(item) {
    vehiculo.textContent = `Solicitud de cotización – ${item.dataset.vehiculo || ""}`;
    cliente.textContent = (item.dataset.nombre || "") + " " + (item.dataset.apellido || "");
    correo.textContent = item.dataset.correo || "";
    telefono.textContent = item.dataset.telefono || "";
    fecha.textContent = item.dataset.fecha || "";
    estado.textContent = item.dataset.estado || "";
    comentario.textContent = item.dataset.comentario || "Sin comentario";
  }

  function cerrarPanel() {
    panel.style.display = "none";
    activeItem = null;
    items.forEach(i => i.classList.remove("active"));
  }

  function abrirPanel(item) {
    panel.style.display = "block";
    cargarDatos(item);
    item.classList.add("active");
    activeItem = item;
  }

  items.forEach(item => {
    item.addEventListener("click", () => {

      if (activeItem === item) {
        cerrarPanel();
        return;
      }

      items.forEach(i => i.classList.remove("active"));
      abrirPanel(item);

    });
  });

  if (items.length > 0) {
    abrirPanel(items[0]);
  }

  const btnResponder = document.getElementById("btn-responder");

  function getCookie(name) {
      let cookieValue = null;
      if (document.cookie && document.cookie !== '') {
          const cookies = document.cookie.split(';');
          for (let cookie of cookies) {
              cookie = cookie.trim();
              if (cookie.startsWith(name + '=')) {
                  cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                  break;
              }
          }
      }
      return cookieValue;
  }

  btnResponder.addEventListener("click", function () {

    if (!activeItem) return;

    const id = activeItem.dataset.id;

    fetch(`cotizacion/${id}/responder/`, {
      method: "POST",
      headers: {
        "X-CSRFToken": getCookie("csrftoken"),
      }
    })
    .then(res => res.json())
    .then(data => {
      if (data.ok) {
        estado.textContent = "respondido";
        activeItem.dataset.estado = "respondido";
        location.reload();
      }
    });

  });

});