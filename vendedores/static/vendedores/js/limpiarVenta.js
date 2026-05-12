function desbloquearCampos() {
  document.getElementById("nombre_1").disabled = false;
  document.getElementById("apellido_1").disabled = false;
  document.getElementById("correo").disabled = false;
  document.getElementById("telefono").disabled = false;
}

document.getElementById("btn-limpiar").addEventListener("click", () => {

  document.getElementById("buscar-cliente").value = "";
  document.getElementById("nombre_1").value = "";
  document.getElementById("nombre_2").value = "";
  document.getElementById("apellido_1").value = "";
  document.getElementById("apellido_2").value = "";
  document.getElementById("telefono").value = "";
  document.getElementById("correo").value = "";
  document.getElementById("cedula").value = "";

  document.getElementById("resultados-clientes").innerHTML = "";

  desbloquearCampos();
});