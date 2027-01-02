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
# Use develop branch (has working recipes from Dec 2026) with setup_commands to patch libthorvg
p4a.branch = develop
p4a.setup_commands = |
    # Fix libthorvg recipe: handle empty glob for clang_lib_dir
    RECIPE=/home/runner/work/YTmp3/YTmp3/.buildozer/android/platform/python-for-android/pythonforandroid/recipes/libthorvg/__init__.py
    sed -i 's/clang_lib_dir = glob(pattern)\[0\]/matches = glob(pattern); clang_lib_dir = matches[0] if matches else None/' "$RECIPE"
    sed -i '/clang_lib_dir = matches\[0\] if matches else None/a\        if not clang_lib_dir:\n            import os\n            pattern = os.path.join(build_dir, \"build\", \"install\", \"lib\", \"clang\", \"*\", \"lib\")\n            matches = glob.glob(pattern)\n            clang_lib_dir = matches[0] if matches else None' "$RECIPE"
    sed -i '/clang_lib_dir = matches\[0\] if matches else None/a\        if not clang_lib_dir:\n            pattern = os.path.join(build_dir, \"**\", \"lib\", \"clang\", \"*\", \"lib\")\n            matches = glob.glob(pattern, recursive=True)\n            clang_lib_dir = matches[0] if matches else None' "$RECIPE"
    sed -i '/clang_lib_dir = matches\[0\] if matches else None/a\        if not clang_lib_dir:\n            return' "$RECIPE"
    # Fix pyjnius version from 1.7.0 to 1.9.0
    RECIPE2=/home/runner/work/YTmp3/YTmp3/.buildozer/android/platform/python-for-android/pythonforandroid/recipes/pyjnius/__init__.py
    sed -i 's/version = .1.7.0./version = \"1.9.0\"/' "$RECIPE2"
    sed -i 's/version = .1.7.0./version = \"1.9.0\"/' "$RECIPE2"

# ── Permissions ───────────────────────────────────────────────────────────────
android.permissions = INTERNET,FOREGROUND_SERVICE,WAKE_LOCK

# ── Requirements ──────────────────────────────────────────────────────────────
# kivy 2.3.0 compiles cleanly with current NDK; 2.3.1 has SDL2 C errors
# charset-normalizer is a transitive dep of requests; omit to avoid wheel issues on Py3.14
requirements = python3, kivy==2.3.0, yt_dlp, certifi, urllib3, idna

# ── Architecture ──────────────────────────────────────────────────────────────
android.archs   = arm64-v8a
orientation     = portrait

# ── Build settings ────────────────────────────────────────────────────────────
[buildozer]
log_level  = 2
warn_on_root = 1