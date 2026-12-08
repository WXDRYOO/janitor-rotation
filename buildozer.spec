[app]
android.ndk = 25b
title = CleanRota
package.name = cleanrota
package.domain = org.cvsu

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
source.exclude_patterns = tests.py,test_*.py,ui_smoke.py

version = 0.1
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0

orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
