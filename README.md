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

## Compilar e instalar en iPhone

El workflow **iOS build** compila la app en macOS con Xcode al actualizar el
proyecto iOS y también puede ejecutarse manualmente desde GitHub Actions.
Publica el directorio `.app` completo, sin firmar, para inspección. El `.app`
no se instala directamente en el iPhone. También publica un `.ipa` con el
bundle dentro de `Payload/`; sin secrets de firma, el paquete queda sin firmar
para herramientas/dispositivos que acepten ese formato.
Antes de compilar, la Action aplica ajustes de compatibilidad de Swift SDK y
aumenta la intensidad de Music Haptics en el checkout temporal de iOS; no
modifica ni publica NightFramework. Mantiene el ritmo de los pulsos originales.

Para que la Action firme el `.ipa` para instalación normal en un iPhone,
configura estos GitHub Actions secrets:

- Registra el Bundle ID `com.krimio24.nfdemo` como App ID y crea un provisioning
  profile para ese mismo identificador. Si eliges otro Bundle ID, actualiza
  `app.package` en `ios/app.toml` para que coincidan.
- Si NightFramework es privado o el workflow no puede clonarlo, crea el secret
  `NIGHTFRAMEWORK_READ_TOKEN` con un fine-grained token de solo lectura
  (`Contents: read`) para `Krimio24/NightFramework`.
- `IOS_CERTIFICATE_P12_BASE64`: certificado Apple Development en formato P12,
  codificado en Base64.
- `IOS_CERTIFICATE_PASSWORD`: contraseña del P12.
- `IOS_PROVISIONING_PROFILE_BASE64`: perfil de desarrollo/ad hoc codificado en
  Base64. Para instalarlo en un iPhone concreto, el perfil debe incluir su UDID.
- `IOS_TEAM_ID`: identificador del equipo Apple Developer.

Con esos secrets, el workflow firma y publica `NFDemo-iOS.ipa`. Descárgalo de
los artefactos de la ejecución e instálalo en el dispositivo usando Xcode o
Apple Configurator. GitHub-hosted runners no pueden instalar directamente en un
iPhone conectado a tu PC. Sin secrets, la compilación produce solo un `.app`
sin firmar, que no se puede instalar en un iPhone.
