document.addEventListener("DOMContentLoaded", () => {
  let tiempoInicioMs = performance.now();
  let intervaloCrono = null;

  const form = document.getElementById("form-dictamen");
  const chkFalsedad = document.getElementById("sospecha_falsedad");
  const selCausal = document.getElementById("causal_autenticidad");
  const avisoPpf = document.getElementById("aviso-prelacion-ppf");
  const bloque2 = document.getElementById("bloque-2");
  const bloque3 = document.getElementById("bloque-3");
  const alertaError = document.getElementById("alerta-error");
  const cronoDisplay = document.getElementById("cronometro-display");

  function iniciarCronometro() {
    tiempoInicioMs = performance.now();
    if (intervaloCrono) clearInterval(intervaloCrono);
    intervaloCrono = setInterval(() => {
      const seg = (performance.now() - tiempoInicioMs) / 1000;
      cronoDisplay.textContent = `${seg.toFixed(1)} s`;
    }, 100);
  }

  iniciarCronometro();

  // Control preventivo RI-02 y prelación visual Título IV
  chkFalsedad.addEventListener("change", () => {
    const activo = chkFalsedad.checked;
    selCausal.disabled = !activo;
    selCausal.value = activo ? "Ausencia_Seguridad" : "Ninguna";
    avisoPpf.classList.toggle("oculto", !activo);
    bloque2.classList.toggle("bloque-omitido", activo);
    bloque3.classList.toggle("bloque-omitido", activo);
  });

  document.getElementById("btn-nuevo-caso").addEventListener("click", () => {
    form.reset();
    selCausal.disabled = true;
    avisoPpf.classList.add("oculto");
    bloque2.classList.remove("bloque-omitido");
    bloque3.classList.remove("bloque-omitido");
    alertaError.classList.add("oculto");
    iniciarCronometro();
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    alertaError.classList.add("oculto");
    const tiempoHumanoSeg = Number(((performance.now() - tiempoInicioMs) / 1000).toFixed(2));

    const payload = {
      id_caso: document.getElementById("id_caso").value.trim(),
      origen_dato: document.getElementById("origen_dato").value,
      tiempo_humano_seg: tiempoHumanoSeg,
      atributos_billete: {
        sospecha_falsedad: chkFalsedad.checked,
        causal_autenticidad: selCausal.value,
        familia_monetaria: document.getElementById("familia_monetaria").value,
        tipo_cinta: document.getElementById("tipo_cinta").value,
        union_piezas_distintas: document.getElementById("union_piezas_distintas").checked,
        tipo_mensaje: document.getElementById("tipo_mensaje").value,
        area_faltante_cm2: parseFloat(document.getElementById("area_faltante_cm2").value),
        una_sola_pieza: document.getElementById("una_sola_pieza").checked,
        porcentaje_superficie: parseFloat(document.getElementById("porcentaje_superficie").value),
        suciedad_excesiva: document.getElementById("suciedad_excesiva").checked,
        despintado_severo: document.getElementById("despintado_severo").checked
      }
    };

    try {
      const resp = await fetch("/api/v1/dictaminar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      const data = await resp.json();

      if (!resp.ok) {
        alertaError.textContent = data.mensaje || "Error de validación en los atributos capturados.";
        alertaError.classList.remove("oculto");
        return;
      }

      if (intervaloCrono) clearInterval(intervaloCrono);
      renderizarDictamen(data);
    } catch (err) {
      alertaError.textContent = "Error de comunicación con el servidor local Flask.";
      alertaError.classList.remove("oculto");
    }
  });

  function renderizarDictamen(data) {
    document.getElementById("estado-inicial").classList.add("oculto");
    document.getElementById("contenedor-dictamen").classList.remove("oculto");
    document.getElementById("contador-sesion").textContent = data.total_registros_sesion;

    const dic = data.dictamen;
    const xai = data.trazabilidad_xai;
    const tarjeta = document.getElementById("tarjeta-semaforo");
    tarjeta.className = `tarjeta-semaforo estado-${dic.codigo_color_ui}`;

    document.getElementById("res-dictamen-final").textContent = dic.dictamen_final;
    document.getElementById("res-disposicion").textContent = dic.disposicion_operativa;
    document.getElementById("res-autenticidad").textContent = dic.autenticidad;
    document.getElementById("res-valor").textContent = dic.conservacion_valor;
    document.getElementById("res-aptitud").textContent = dic.aptitud_circular;

    document.getElementById("res-latencia").textContent = `Motor: ${data.telemetria.latencia_motor_ms.toFixed(3)} ms`;
    document.getElementById("res-version").textContent = `${xai.version_normativa} (Vigencia: ${xai.fecha_vigencia})`;
    document.getElementById("res-reglas").textContent = xai.reglas_activadas.join(" → ");

    const lista = document.getElementById("lista-traza-xai");
    lista.innerHTML = "";
    xai.detalle_inferencia.forEach((paso) => {
      const li = document.createElement("li");
      li.innerHTML = `<strong>[${paso.id_regla} | ${paso.id_clausula} | salience=${paso.salience}]</strong> ${paso.accion}.<br/><em>Fundamento: ${paso.fundamento_legal}</em>`;
      lista.appendChild(li);
    });
  }
});
