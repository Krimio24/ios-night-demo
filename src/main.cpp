#include <night/night.hpp>
#include "MainScene.h"

int main() {
    NightConfig config = night_default_config();
    config.title = "NFDemo - Music Haptics";
    config.assetsPak = "assets.pak";
    config.startupMusic = "re.laced.up.ogg";
    config.startupMusicVolume = 0.5f;
    config.startupMusicLoop = true;
    config.startupMusicHaptics = true;
    config.system_ui_theme = NIGHT_THEME_MATERIAL_EXPRESSIVE;
    NightGameCallbacks callbacks = {};
    callbacks.on_init = scene_init;
    callbacks.on_update = scene_update;
    callbacks.on_render = scene_render;
    return night_run_game(&config, &callbacks);
}
