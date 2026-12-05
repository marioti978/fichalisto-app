# Fichalisto · app del móvil (PWA)

Cáscara instalable (iPhone y Android, sin tiendas) de la página de fichar. Es **la misma para todos los clientes**:
no contiene datos de ninguna empresa. Cada trabajador entra con su enlace personal
`…/?s=<implementación de Google de su empresa>&t=<su clave>`; la app lo recuerda en el móvil y abre su página.

- Se publica en GitHub Pages (u otro alojamiento estático). La dirección, acabada en «/», va en `APP_MOVIL` de
  `../programa/Codigo.gs`.
- Iconos: `python3 generar_iconos.py`. Si cambias archivos, sube `CACHE` en `sw.js`.

---
© 2026 Mario. Todos los derechos reservados. Prohibida su copia, modificación, distribución o uso sin autorización escrita del autor. El programa de registro de jornada no se publica aquí.
