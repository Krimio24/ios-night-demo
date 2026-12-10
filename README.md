# NFDemo: Music Haptics

Demo de NightFramework donde la canción es la única entrada de Music Haptics:
iOS deriva pulsos de la envolvente OGG con Core Haptics y Android usa el efecto
de sistema HapticGenerator (Android 12+ y dispositivo compatible). No se
requiere un archivo `.ahap`: se proporciona la canción OGG. La interfaz incluye
iOS LiquidGlass y Android Material You/Expressive.

## Proyectos

- `src/` y `scenes/`: demo C++ para Windows.
- `ios/`: proyecto Swift para iOS.
- `android/`: proyecto Java para Android.
- `assets/re.laced.up.ogg`: canción de ejemplo.
