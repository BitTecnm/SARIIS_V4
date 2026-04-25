
(async function() {
  console.log('Mis Reportes JS cargado');
  const reportesGrid = document.getElementById('reportes-grid');
  const statusMessage = document.getElementById('status-message');
  const filtrosBtns = document.querySelectorAll('[data-filtro]');
  let todosReportes = [];
  let filtroActual = 'todos';

  function setStatus(message, type = 'info') {
    if (!statusMessage) return;
    statusMessage.textContent = message;
    statusMessage.className = 'mt-4 rounded-xl border px-4 py-3 text-sm ' +
      (type === 'error'
        ? 'border-red-200 bg-red-50 text-red-700 dark:border-red-700 dark:bg-red-900/20 dark:text-red-300'
        : type === 'success'
          ? 'border-green-200 bg-green-50 text-green-700 dark:border-green-700 dark:bg-green-900/20 dark:text-green-300'
          : 'border-slate-200 bg-slate-50 text-slate-600 dark:border-slate-700 dark:bg-slate-900 dark:text-slate-300');
  }

  setStatus('Cargando reportes...');

  // Obtener todos los reportes
  async function cargarTodosReportes() {
    try {
      const response = await fetch('/api/reportes');
      const data = await response.json();
      
      if (data.success) {
        todosReportes = data.reportes;
        if (todosReportes.length === 0) {
          setStatus('No se encontraron reportes para este usuario', 'info');
        } else {
          setStatus(`Mostrando ${todosReportes.length} reporte${todosReportes.length === 1 ? '' : 's'}`,'success');
        }
        mostrarReportes(todosReportes);
      } else {
        throw new Error(data.message || 'Respuesta inesperada de la API');
      }
    } catch (error) {
      console.error('Error al obtener reportes:', error);
      setStatus('Error al cargar los reportes. Revisa la consola o intenta recargar.', 'error');
      if (reportesGrid) {
        reportesGrid.innerHTML = '<div class="col-span-full text-center py-12 text-red-500"><p>Error al cargar los reportes</p></div>';
      }
    }
  }

  // Mostrar reportes
  function mostrarReportes(reportes) {
    if (reportes.length === 0) {
      reportesGrid.innerHTML = '<div class="col-span-full text-center py-12 text-slate-500"><span class="material-symbols-outlined text-6xl mb-2 block">inbox</span><p>No hay reportes para mostrar</p></div>';
      return;
    }

    reportesGrid.innerHTML = reportes.map(reporte => `
      <div class="relative flex flex-col rounded-xl border border-slate-200 bg-white p-5 shadow-sm transition-shadow hover:shadow-lg dark:border-slate-700 dark:bg-slate-900">
        <div class="mb-3 flex items-start justify-between">
          <div class="rounded bg-slate-100 px-2 py-1 text-xs font-bold uppercase tracking-wider text-slate-500 dark:bg-slate-800 dark:text-slate-400">
            #Reporte-${reporte.id}
          </div>
          <span class="flex items-center gap-1 rounded-full ${getEstadoColor(reporte.estado)} px-3 py-1 text-xs font-medium">
            <span class="material-symbols-outlined text-[16px]">${getEstadoIcon(reporte.estado)}</span>
            ${reporte.estado}
          </span>
        </div>
        <h4 class="mb-1 text-lg font-bold text-slate-900 dark:text-white line-clamp-2">${reporte.titulo}</h4>
        ${reporte.descripcion ? `<p class="mb-4 text-sm text-slate-500 line-clamp-3 dark:text-slate-400">${reporte.descripcion}</p>` : ''}
        <div class="mt-auto flex flex-col gap-3 text-xs text-slate-400 border-t border-slate-100 pt-3 dark:border-slate-800">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[16px]">calendar_today</span>
            ${new Date(reporte.fecha_creacion).toLocaleDateString('es-MX')} a las ${new Date(reporte.fecha_creacion).toLocaleTimeString('es-MX', {hour: '2-digit', minute:'2-digit'})}
          </div>
          ${reporte.area ? `<div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[16px]">location_on</span>
            ${reporte.area}${reporte.edificio ? ' - ' + reporte.edificio : ''}
          </div>` : ''}
        </div>
      </div>
    `).join('');
  }

  // Filtrar reportes
  function filtrarReportes(filtro) {
    if (filtro === 'todos') {
      mostrarReportes(todosReportes);
    } else {
      const filtrados = todosReportes.filter(r => r.estado === filtro);
      mostrarReportes(filtrados);
    }
    
    filtroActual = filtro;
    actualizarBotonesFiltro();
  }

  // Actualizar estado visual de botones de filtro
  function actualizarBotonesFiltro() {
    filtrosBtns.forEach(btn => {
      const filtro = btn.getAttribute('data-filtro');
      if (filtro === filtroActual) {
        btn.classList.remove('bg-slate-100', 'text-slate-900', 'dark:bg-slate-800', 'dark:text-white');
        btn.classList.add('bg-primary', 'text-white');
      } else {
        btn.classList.remove('bg-primary', 'text-white');
        btn.classList.add('bg-slate-100', 'text-slate-900', 'dark:bg-slate-800', 'dark:text-white');
      }
    });
  }

  // Obtener color según estado
  function getEstadoColor(estado) {
    const colores = {
      'Pendiente': 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900/30 dark:text-yellow-400',
      'En Proceso': 'bg-blue-100 text-blue-800 dark:bg-blue-900/30 dark:text-blue-400',
      'Resuelto': 'bg-green-100 text-green-800 dark:bg-green-900/30 dark:text-green-400',
    };
    return colores[estado] || 'bg-slate-100 text-slate-800 dark:bg-slate-800 dark:text-slate-400';
  }

  // Obtener icono según estado
  function getEstadoIcon(estado) {
    const iconos = {
      'Pendiente': 'pending_actions',
      'En Proceso': 'loop',
      'Resuelto': 'check_circle',
    };
    return iconos[estado] || 'info';
  }

  // Event listeners para filtros
  filtrosBtns.forEach(btn => {
    btn.addEventListener('click', function() {
      const filtro = this.getAttribute('data-filtro');
      filtrarReportes(filtro);
    });
  });

  // Funcionalidad del modal de perfil
  const btnPerfil = document.getElementById('btn-perfil');
  const modalPerfil = document.getElementById('modal-perfil');
  const btnCerrarModal = document.getElementById('btn-cerrar-modal');

  if (btnPerfil) {
    btnPerfil.addEventListener('click', function() {
      modalPerfil.classList.remove('hidden');
      document.body.style.overflow = 'hidden';
    });
  }

  if (btnCerrarModal) {
    btnCerrarModal.addEventListener('click', function() {
      modalPerfil.classList.add('hidden');
      document.body.style.overflow = 'auto';
    });
  }

  // Cerrar modal al hacer click fuera
  if (modalPerfil) {
    modalPerfil.addEventListener('click', function(e) {
      if (e.target === modalPerfil) {
        modalPerfil.classList.add('hidden');
        document.body.style.overflow = 'auto';
      }
    });
  }

  // Cerrar modal con tecla Escape
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape' && modalPerfil && !modalPerfil.classList.contains('hidden')) {
      modalPerfil.classList.add('hidden');
      document.body.style.overflow = 'auto';
    }
  });

  // Lógica de estado en línea
  const statusIndicator = document.getElementById('status-indicator');
  let isOnline = true; // Estado del usuario (en línea)
  
  function updateOnlineStatus() {
    if (statusIndicator) {
      if (isOnline) {
        statusIndicator.classList.remove('bg-gray-400');
        statusIndicator.classList.add('bg-green-500');
      } else {
        statusIndicator.classList.remove('bg-green-500');
        statusIndicator.classList.add('bg-gray-400');
      }
    }
  }

  // Detectar cambio de pestaña (el usuario se va de la app)
  document.addEventListener('visibilitychange', function() {
    isOnline = !document.hidden;
    updateOnlineStatus();
  });

  // Detectar inactividad (si no hay movimiento por X segundos)
  let inactivityTimeout;
  const INACTIVITY_TIME = 5 * 60 * 1000; // 5 minutos

  function resetInactivityTimer() {
    clearTimeout(inactivityTimeout);
    isOnline = true;
    updateOnlineStatus();

    inactivityTimeout = setTimeout(() => {
      isOnline = false;
      updateOnlineStatus();
    }, INACTIVITY_TIME);
  }

  document.addEventListener('mousemove', resetInactivityTimer);
  document.addEventListener('keypress', resetInactivityTimer);
  document.addEventListener('click', resetInactivityTimer);

  // Inicializar estado
  updateOnlineStatus();

  // Cargar reportes al iniciar
  cargarTodosReportes();
})();
