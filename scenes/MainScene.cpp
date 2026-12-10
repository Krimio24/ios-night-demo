#include <night/night.hpp>

static bool musicPlaying = true;
static const char* statusText = "Haptics are generated from the song";

void scene_init(void*) {
    night::SystemUI::setTheme(NIGHT_THEME_MATERIAL_EXPRESSIVE);
    night::SystemUI::snackBar("Music Haptics", "NFDemo is ready", 3.0f);
}

void scene_update(float, void*) {
}

void scene_render(void*) {
    night::AppLayer::clear(night_rgba(18, 15, 28, 255));

    NightRect panel = {24.0f, 24.0f, 420.0f, 220.0f};
    night::UILayer::panel(panel, night_rgba(55, 48, 78, 238),
                          night_rgba(190, 160, 255, 210));
    night::UILayer::label(48.0f, 48.0f, "NFDemo Music Haptics", 2.0f,
                          night_rgba(248, 244, 255, 255));
    night::UILayer::label(48.0f, 82.0f, "Material You / Expressive on Android",
                          1.0f, night_rgba(205, 190, 235, 255));
    night::UILayer::label(48.0f, 104.0f, "LiquidGlass on iOS",
                          1.0f, night_rgba(205, 190, 235, 255));

    NightRect musicButton = {48.0f, 144.0f, 150.0f, 48.0f};
    if (night::UILayer::button(musicButton, musicPlaying ? "Pause music" : "Play music",
                               night_rgba(208, 188, 255, 255),
                               night_rgba(28, 24, 38, 255))) {
        if (musicPlaying) night::Audio::pauseMusic();
        else night::Audio::resumeMusic();
        musicPlaying = !musicPlaying;
    }

    night::UILayer::label(212.0f, 160.0f, "Haptics: ON", 1.0f,
                          night_rgba(150, 255, 190, 255));
    night::UILayer::label(48.0f, 212.0f, statusText, 1.0f,
                          night_rgba(150, 255, 190, 255));
}
