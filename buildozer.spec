[app]
title = LiveLink Mobile
package.name = livelinkmobile
package.domain = org.vitorpngyt
source.dir = .
source.include_exts = py,json,md
source.exclude_dirs = .git,tests,docs,.github,.buildozer,bin
version = 0.1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

[android]
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.permissions = INTERNET
android.accept_sdk_license = True

# CI build target: Android arm64 debug APK.
