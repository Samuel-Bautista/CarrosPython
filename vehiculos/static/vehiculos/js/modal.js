function abrirModal(id, nombre) {
  document.getElementById("vehiculoId").value = id;
  document.getElementById("vehiculoNombre").value = nombre;
  document.getElementById("modalCotizacion").showModal();
}

function cerrarModal() {
  document.getElementById("modalCotizacion").close();
}