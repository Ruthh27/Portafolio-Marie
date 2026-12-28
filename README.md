# Portafolio de Mari Cardoza

Sitio de portafolio 2026: campañas, redes sociales e ilustración. El inicio es la Cabina de Retratos de Mari: se mete una moneda e imprime una tira con cada proyecto. Una sola página, sin paso de compilación.

- `index.html`: todo el sitio.
- `pz/`: piezas sueltas de cada proyecto, con transparencia. `mini/`: la imagen que sale en la pantalla de la cabina.
- `img/`: títulos dibujados, adornos y autorretrato de Mari en vector, y la portada para compartir.
- `js/matter.min.js`: gravedad de los stickers (Matter.js, licencia MIT).
- `fuentes/`: tipografía Lexend (licencia abierta OFL).
- `herramientas/piezas.py`: separa las piezas de un PDF de Illustrator. Con láminas completas, pon `INICIO = 0`.

## Agregar un proyecto

En `index.html` hay dos listas:

- `P`: `['clave','Nombre','Marca y fecha','#color',['Pieza 1','Pieza 2'],'miniatura']`
- `Z`: `clave:[[número de archivo, ancho px, alto px, renglón de la lista], ...]`, en el orden de la tira.

Las piezas van en `pz/CLAVEn.webp` y la miniatura en `mini/`.
