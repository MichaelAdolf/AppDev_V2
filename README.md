Future versions of Flutter will fail to build if your app uses plugins that apply KGP.
Running Gradle task 'assembleDebug'...              

Running Gradle task 'assembleDebug'...              
Please check the changelogs of these plugins and upgrade to a version that supports Built-in Kotlin.
Running Gradle task 'assembleDebug'...              
If no such version exists, report the issue to the plugin. If necessary, here is a guide on filing 
Running Gradle task 'assembleDebug'...              
an issue against a plugin: https://docs.flutter.dev/release/breaking-changes/migrate-to-built-in-kotlin/for-app-developers#report-incompatible-kotlin-gradle-plugin-usage-to-plugin-authors
Running Gradle task 'assembleDebug'...              

Running Gradle task 'assembleDebug'...              
If you are a plugin author, please migrate your plugin to Built-in Kotlin using this guide: https://docs.flutter.dev/release/breaking-changes/migrate-to-built-in-kotlin/for-plugin-authors
Running Gradle task 'assembleDebug'...                             77,8s
√ Built build\app\outputs\flutter-apk\app-debug.apk
Installing build\app\outputs\flutter-apk\app-debug.apk...           5,5s
I/FlutterActivityAndFragmentDelegate(24463): If you are attempting to set --enable-dart-profiling via Intent extras to launch a Flutter component outside of using the Flutter CLI, note that support for setting engine flags on Android via Intent will soon be dropped; see https://github.com/flutter/flutter/issues/180686 for more information on this breaking change. To migrate, set --enable-dart-profiling or any other flags specified via Intent extras on the command line instead or see https://github.com/flutter/flutter/blob/main/docs/engine/Flutter-Android-Engine-Flags.md for alternative methods.
D/FlutterJNI(24463): Beginning load of flutter...
D/FlutterJNI(24463): flutter (null) was loaded normally!
I/flutter (24463): [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
D/FlutterRenderer(24463): Width is zero. 0,0
Syncing files to device 25028RN03Y...               
I/mple.jarvis_app(24463): Compiler allocated 4986KB to compile void android.view.ViewRootImpl.performTraversals()
Syncing files to device 25028RN03Y...               
D/FlutterRenderer(24463): Width is zero. 0,0
Syncing files to device 25028RN03Y...                              156ms
I/mple.jarvis_app(24463): hook_module_init libgui_unisoc_utils.so over, map size:3, library handle:0xaef93a57e8476461
I/UnisocBufferQueueHelper(24463): Unisoc-Graphics: UnisocBufferQueueHelper create, this:0xb400006ed1d29960, size:88
I/mple.jarvis_app(24463): createUnisocBufferQueueHelperFactory success, get instance 0xb400006ed1d29960
I/mple.jarvis_app(24463): Unisoc-Graphics: UnisocFrameRecord create, this:0xb400006ed1db3b40, size:296, enable:0
I/mple.jarvis_app(24463): createUnisocFrameRecordFactory success, get instance 0xb400006ed1db3b40
D/FlutterJNI(24463): Sending viewport metrics to the engine.

Flutter run key commands.
r Hot reload. 
R Hot restart.
h List all available interactive commands.
d Detach (terminate "flutter run" but leave
application running).
c Clear the screen
q Quit (terminate the application on the device).

A Dart VM Service on 25028RN03Y is available at:
http://127.0.0.1:58313/-ldJFKJxUYI=/
The Flutter DevTools debugger and profiler on
25028RN03Y is available at:
http://127.0.0.1:58313/-ldJFKJxUYI=/devtools/?uri=ws
://127.0.0.1:58313/-ldJFKJxUYI=/ws
W/libc    (24463): Access denied finding property "persist.vendor.gpu.fbc"
I/mali_gralloc(24463): Unisoc: get compress property: persist.vendor.gpu.fbc (1)
E/mali_gralloc(24463): Requested R8 format is not supported with this allocator. R8 format is only supported with the AIDL allocator
E/mali_gralloc(24463): ERROR: Unrecognized and/or unsupported format R8 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(24463): ERROR: Unrecognized and/or unsupported format RGBA_10101010 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(24463): Requested R8 format is not supported with this allocator. R8 format is only supported with the AIDL allocator
E/mali_gralloc(24463): ERROR: Unrecognized and/or unsupported format R8 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(24463): ERROR: Unrecognized and/or unsupported format RGBA_10101010 and usage TEXTURE + RENDER + HWC
D/mali_gralloc(24463): register: id=23400000450, handle=0xb400006f2c06e160, importpid=24463
W/libc    (24463): Access denied finding property "persist.vendor.gpu.ionmemtrack"
I/mali_gralloc(24463): initIonKernelMemtrack open devices:/dev/systemheap success, fd:211
D/mali_gralloc(24463): register: id=23400000450, handle=0xb400006f2c06e4e0, importpid=24463
D/mali_gralloc(24463): unregister: id=23400000450, handle=0xb400006f2c06e4e0, base=0x0, importpid=24463, clone_count=1
D/mali_gralloc(24463): register: id=23400000451, handle=0xb400006f2c06e4e0, importpid=24463
D/mali_gralloc(24463): register: id=23400000451, handle=0xb400006f2c06e5c0, importpid=24463
D/mali_gralloc(24463): unregister: id=23400000451, handle=0xb400006f2c06e5c0, base=0x0, importpid=24463, clone_count=1
D/mali_gralloc(24463): register: id=23400000452, handle=0xb400006f2c06e5c0, importpid=24463
D/mali_gralloc(24463): register: id=23400000452, handle=0xb400006f2c06e6a0, importpid=24463
D/mali_gralloc(24463): unregister: id=23400000452, handle=0xb400006f2c06e6a0, base=0x0, importpid=24463, clone_count=1
D/mali_gralloc(24463): register: id=23400000453, handle=0xb400006f2c06e6a0, importpid=24463
D/mali_gralloc(24463): register: id=23400000453, handle=0xb400006f2c06e780, importpid=24463
D/mali_gralloc(24463): unregister: id=23400000453, handle=0xb400006f2c06e780, base=0x0, importpid=24463, clone_count=1
D/mali_gralloc(24463): register: id=23400000454, handle=0xb400006f2c06e780, importpid=24463
D/mali_gralloc(24463): register: id=23400000454, handle=0xb400006f2c06e860, importpid=24463
D/mali_gralloc(24463): unregister: id=23400000454, handle=0xb400006f2c06e860, base=0x0, importpid=24463, clone_count=1
W/Choreographer(24463): Already have a pending vsync event.  There should only be one at a time.
D/JARVIS_WS(24463): Verbinde mit ws://192.168.178.47:1880/endpoint/ws/jarvis-router
D/JARVIS_WAKEWORD(24463): Listening gestartet
D/JARVIS_SERVICE(24463): Foreground Service läuft
D/JARVIS_WS(24463): Verbinde mit ws://192.168.178.47:1880/endpoint/ws/jarvis-router
D/JARVIS_WS(24463): WebSocket verbunden
D/JARVIS_WS(24463): WebSocket verbunden
I/Choreographer(24463): Skipped 92 frames!  The application may be doing too much work on its main thread.
D/mali_gralloc(24463): register: id=23400000455, handle=0xb400006e0f285580, importpid=24463
I/HWUI    (24463): Davey! duration=1554ms; Flags=1, FrameTimelineVsyncId=1149815, IntendedVsync=3266923598335, Vsync=3268451642067, InputEventId=0, HandleInputStart=3268455149623, AnimationStart=3268455154392, PerformTraversalsStart=3268455155892, DrawStart=3268458735700, FrameDeadline=3266940265002, FrameInterval=3268454655507, FrameStartTime=16609171, SyncQueued=3268460244315, SyncStart=3268460570969, IssueDrawCommandsStart=3268461518777, SwapBuffers=3268476317700, FrameCompleted=3268478442430, DequeueBufferDuration=4353346, QueueBufferDuration=1151692, GpuCompleted=3268477395469, SwapBuffersCompleted=3268478442430, DisplayPresentTime=68719476744, CommandSubmissionCompleted=3268476317700, 
D/ProfileInstaller(24463): Installing profile for com.example.jarvis_app
I/flutter (24463): [VOICE] Initialisierung: available=true
D/FlutterJNI(24463): Sending viewport metrics to the engine.
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/mple.jarvis_app(24463): userfaultfd: MOVE ioctl seems unsupported: Connection timed out
W/mple.jarvis_app(24463): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/base.apk' with 1 weak references
W/mple.jarvis_app(24463): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.arm64_v8a.apk' with 1 weak references
W/mple.jarvis_app(24463): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.de.apk' with 1 weak references
W/mple.jarvis_app(24463): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.xhdpi.apk' with 1 weak references
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Sprache erkannt
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Sprache erkannt
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
D/JARVIS_WAKEWORD(24463): Sprache erkannt
D/JARVIS_WAKEWORD(24463): Sprachende
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Bereit für Wakeword
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Fehler: 7
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(24463): Listening gestartet
W/AidlConversionCppNdk(24463): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
