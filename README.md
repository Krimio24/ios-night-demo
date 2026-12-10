# ios-night-demo

Demo de NightFramework con reproducción de música, Haptics Core Haptics/AHAP
y interfaz adaptable a iOS LiquidGlass y Android Material You/Expressive.

## Proyectos

- `src/` y `scenes/`: demo principal C++ para Windows.
- `ios/`: proyecto Swift generado para iOS.
- `android/`: proyecto Java generado para Android.
- `assets/music_demo.ahap`: patrón Haptic Audio Pattern de Apple.
- `assets/re.laced.up.ogg`: música de ejemplo.

## Compilar

Desde Windows:

```powershell
python D:\NightFramework\tools\night.py build D:\ios-night-demo
python D:\NightFramework\tools\night.py build D:\ios-night-demo\android
```

El proyecto iOS debe compilarse desde macOS con Xcode.
