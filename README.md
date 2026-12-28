# Portafolio de Mari Cardoza

Sitio de portafolio 2026: campañas, redes sociales e ilustración. Una sola página, sin frameworks ni paso de compilación.

- `index.html`: todo el sitio.
- `pz/`: piezas sueltas de cada proyecto, con transparencia. `mini/`: las miniaturas de los pétalos.
- `img/`: títulos dibujados, adornos y autorretrato de Mari en vector, y la portada para compartir.
- `fuentes/`: tipografía Lexend (licencia abierta OFL).
- `herramientas/piezas.py`: separa las piezas de un PDF de Illustrator. Con láminas completas, pon `INICIO = 0`.

## Agregar un proyecto

En `index.html` hay dos listas:

- `P`: `['clave','Nombre','Marca y fecha','#color',['Pieza 1','Pieza 2'],'miniatura']`
- `Z`: `clave:[[número de archivo, izquierda %, arriba %, ancho %, ancho px, alto px, renglón de la lista], ...]`, de atrás hacia adelante.

Las piezas van en `pz/CLAVEn.webp` y la miniatura en `mini/`.
