[app]
title           = YTMusic
package.name    = ytmusic
package.domain  = org.ytmusic
version         = 1.1

source.dir      = .
source.include_exts = py,png,jpg,kv,atlas

# ── Android targets ───────────────────────────────────────────────────────────
android.minapi  = 24
android.api     = 33
android.ndk     = 25c
android.buildtools = 33.0.0

# Accept Android SDK license (required for sdkmanager to download components)
android.accept_sdk_license = True

# Skip SDK update to avoid buildozer bug #2067:
# buildozer parses '38.0.0-rc2' as '38.0.0rc2', then tries to install
# 'build-tools;38.0.0rc2' which doesn't exist → 'Aidl not found'
# With skip_update = True, buildozer uses pre-installed build-tools 33.0.0
android.skip_update = True

# ── Python-for-Android ────────────────────────────────────────────────────────
# Pin to a stable release tag that works with kivy 2.3.x
p4a.tag = 2024.06.16

# ── Permissions ───────────────────────────────────────────────────────────────
android.permissions = INTERNET,FOREGROUND_SERVICE,WAKE_LOCK

# ── Requirements ──────────────────────────────────────────────────────────────
# kivy 2.3.1 has fixes for SDL2 compilation with newer NDKs
# charset-normalizer is a transitive dep of requests; omit to avoid wheel issues on Python 3.14
requirements = python3, kivy==2.3.1, yt_dlp, certifi, urllib3, idna

# ── Architecture ──────────────────────────────────────────────────────────────
android.archs   = arm64-v8a
orientation     = portrait

# ── Build settings ────────────────────────────────────────────────────────────
[buildozer]
log_level  = 2
warn_on_root = 1