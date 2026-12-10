# Web de Mazzo_TCG

Web pública de Mazzo_TCG: https://mazzotcg.github.io
Solo la web. El código de la app, la extensión y el servidor está en el repositorio privado `mazzo-tcg`.

## Cómo se publica
- Lo que está en la rama **`main`** es lo que se ve en internet: GitHub Pages lo publica solo en uno o dos minutos.
- Los cambios se preparan en una **rama aparte** (por ejemplo `web/novedades-0.25`) y se abre un Pull Request. Hasta que se fusiona, no se publica nada.
- En cada Pull Request se comprueba que no haya enlaces rotos ni imágenes que falten (`.github/workflows/comprobar.yml`).
- Aquí solo entra lo que ya está publicado o a punto: nada de pruebas.

## Estructura
| Carpeta | Qué es |
|---|---|
| `index.html` | Portada en español |
| `en/` | Portada en inglés |
| `privacidad/` | Política de privacidad (es/en). La usan la Chrome Web Store y el inicio de sesión con Google: **no cambiar su dirección** |
| `terminos/` | Condiciones de uso (es/en), con los avisos de Riot (Legal Jibber Jabber) y de Wizards (Fan Content Policy). La pide Riot para la clave de Riftbound: **no cambiar su dirección** |
| `assets/` | Estilos (`estilo.css`), icono, capturas y tipografía Barlow Semi Condensed (licencia OFL en `assets/OFL.txt`) |
| `app/` | **Versión web de la app** (https://mazzotcg.github.io/app/). No se edita a mano: la construye el flujo «Web: construir la versión web» de `mazzo-tcg` (ver `docs/version-web.md` allí) |
| `404.html` | Página de «no existe». Además manda las pantallas de la app (`/app/mazo/…`) a `/app/?ruta=…`, porque no son archivos |
| `herramientas/` | Comprobación de enlaces |

Más adelante: `descargas/` (versiones estables) y `novedades/` (cambios de cada versión publicada).

## Direcciones que dependen de esta web
- Chrome Web Store → política de privacidad: `https://mazzotcg.github.io/privacidad/`
- Google Cloud (proyecto Mazzo-TCG) → Información de la marca: página principal `https://mazzotcg.github.io/`, privacidad la de arriba, dominio autorizado `mazzotcg.github.io`
