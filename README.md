PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app> flutter run
Launching lib\main.dart on 25028RN03Y in debug mode...
WARNING: Your app uses the following plugins that apply Kotlin Gradle Plugin (KGP): flutter_tts, speech_to_text, wakelock_plus
Future versions of Flutter will fail to build if your app uses plugins that apply KGP.

Please check the changelogs of these plugins and upgrade to a version that supports Built-in Kotlin.
If no such version exists, report the issue to the plugin. If necessary, here is a guide on filing 
an issue against a plugin: https://docs.flutter.dev/release/breaking-changes/migrate-to-built-in-kotlin/for-app-developers#report-incompatible-kotlin-gradle-plugin-usage-to-plugin-authors

If you are a plugin author, please migrate your plugin to Built-in Kotlin using this guide: https://docs.flutter.dev/release/breaking-changes/migrate-to-built-in-kotlin/for-plugin-authors
Running Gradle task 'assembleDebug'...                            136,6s
√ Built build\app\outputs\flutter-apk\app-debug.apk
Installing build\app\outputs\flutter-apk\app-debug.apk...           6,5s
I/FlutterActivityAndFragmentDelegate(11244): If you are attempting to set --enable-dart-profiling via Intent extras to launch a Flutter component outside of using the Flutter CLI, note that support for setting engine flags on Android via Intent will soon be dropped; see https://github.com/flutter/flutter/issues/180686 for more information on this breaking change. To migrate, set --enable-dart-profiling or any other flags specified via Intent extras on the command line instead or see https://github.com/flutter/flutter/blob/main/docs/engine/Flutter-Android-Engine-Flags.md for alternative methods.
D/FlutterJNI(11244): Beginning load of flutter...
D/FlutterJNI(11244): flutter (null) was loaded normally!
I/flutter (11244): [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
D/FlutterRenderer(11244): Width is zero. 0,0
Syncing files to device 25028RN03Y...                              181ms

Flutter run key commands.
r Hot reload. 
R Hot restart.
h List all available interactive commands.
d Detach (terminate "flutter run" but leave application running).
c Clear the screen
q Quit (terminate the application on the device).

A Dart VM Service on 25028RN03Y is available at: http://127.0.0.1:61837/RV7VLsWYNYs=/
The Flutter DevTools debugger and profiler on 25028RN03Y is available at:
http://127.0.0.1:61837/RV7VLsWYNYs=/devtools/?uri=ws://127.0.0.1:61837/RV7VLsWYNYs=/ws
I/mple.jarvis_app(11244): Compiler allocated 4986KB to compile void android.view.ViewRootImpl.performTraversals()
D/FlutterRenderer(11244): Width is zero. 0,0
I/mple.jarvis_app(11244): hook_module_init libgui_unisoc_utils.so over, map size:3, library handle:0xa882482adbf3eda5
I/UnisocBufferQueueHelper(11244): Unisoc-Graphics: UnisocBufferQueueHelper create, this:0xb400006ed1e24c00, size:88
I/mple.jarvis_app(11244): createUnisocBufferQueueHelperFactory success, get instance 0xb400006ed1e24c00
I/mple.jarvis_app(11244): Unisoc-Graphics: UnisocFrameRecord create, this:0xb400006ed1d61c80, size:296, enable:0
I/mple.jarvis_app(11244): createUnisocFrameRecordFactory success, get instance 0xb400006ed1d61c80
D/FlutterJNI(11244): Sending viewport metrics to the engine.
W/libc    (11244): Access denied finding property "persist.vendor.gpu.fbc"
I/mali_gralloc(11244): Unisoc: get compress property: persist.vendor.gpu.fbc (1)
E/mali_gralloc(11244): Requested R8 format is not supported with this allocator. R8 format is only supported with the AIDL allocator
E/mali_gralloc(11244): ERROR: Unrecognized and/or unsupported format R8 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(11244): ERROR: Unrecognized and/or unsupported format RGBA_10101010 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(11244): Requested R8 format is not supported with this allocator. R8 format is only supported with the AIDL allocator
E/mali_gralloc(11244): ERROR: Unrecognized and/or unsupported format R8 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(11244): ERROR: Unrecognized and/or unsupported format RGBA_10101010 and usage TEXTURE + RENDER + HWC
D/mali_gralloc(11244): register: id=23400000078, handle=0xb400006f22818160, importpid=11244
W/libc    (11244): Access denied finding property "persist.vendor.gpu.ionmemtrack"
I/mali_gralloc(11244): initIonKernelMemtrack open devices:/dev/systemheap success, fd:211
D/mali_gralloc(11244): register: id=23400000078, handle=0xb400006f228184e0, importpid=11244
D/mali_gralloc(11244): unregister: id=23400000078, handle=0xb400006f228184e0, base=0x0, importpid=11244, clone_count=1
D/mali_gralloc(11244): register: id=23400000079, handle=0xb400006f228184e0, importpid=11244
D/mali_gralloc(11244): register: id=23400000079, handle=0xb400006f228185c0, importpid=11244
D/mali_gralloc(11244): unregister: id=23400000079, handle=0xb400006f228185c0, base=0x0, importpid=11244, clone_count=1
D/mali_gralloc(11244): register: id=2340000007a, handle=0xb400006f228185c0, importpid=11244
D/mali_gralloc(11244): register: id=2340000007a, handle=0xb400006f228186a0, importpid=11244
D/mali_gralloc(11244): unregister: id=2340000007a, handle=0xb400006f228186a0, base=0x0, importpid=11244, clone_count=1
D/mali_gralloc(11244): register: id=2340000007b, handle=0xb400006f228186a0, importpid=11244
D/mali_gralloc(11244): register: id=2340000007b, handle=0xb400006f22818780, importpid=11244
D/mali_gralloc(11244): unregister: id=2340000007b, handle=0xb400006f22818780, base=0x0, importpid=11244, clone_count=1
D/mali_gralloc(11244): register: id=2340000007c, handle=0xb400006f22818780, importpid=11244
D/mali_gralloc(11244): register: id=2340000007c, handle=0xb400006f22818860, importpid=11244
D/mali_gralloc(11244): unregister: id=2340000007c, handle=0xb400006f22818860, base=0x0, importpid=11244, clone_count=1
W/DisplayEventDispatcher(11244): Vsync time out! vsyncScheduleDelay=377ms
W/Choreographer(11244): Already have a pending vsync event.  There should only be one at a time.
W/Choreographer(11244): Already have a pending vsync event.  There should only be one at a time.
D/JARVIS_WS(11244): Verbinde mit ws://192.168.178.47:1880/endpoint/ws/jarvis-router
D/JARVIS_WAKEWORD(11244): Listening gestartet
D/JARVIS_SERVICE(11244): Foreground Service läuft
I/Choreographer(11244): Skipped 110 frames!  The application may be doing too much work on its main thread.
D/mali_gralloc(11244): register: id=2340000007d, handle=0xb400006e0d50ef60, importpid=11244
I/HWUI    (11244): Davey! duration=1891ms; Flags=1, FrameTimelineVsyncId=7157, IntendedVsync=222740693711, Vsync=224575556521, InputEventId=0, HandleInputStart=224584142800, AnimationStart=224584146069, PerformTraversalsStart=224584147415, DrawStart=224591654877, FrameDeadline=222757360378, FrameInterval=224583573108, FrameStartTime=16680571, SyncQueued=224605691915, SyncStart=224605807877, IssueDrawCommandsStart=224608547454, SwapBuffers=224629458031, FrameCompleted=224632416569, DequeueBufferDuration=4850769, QueueBufferDuration=639885, GpuCompleted=224629912069, SwapBuffersCompleted=224632416569, DisplayPresentTime=8449085419133953647, CommandSubmissionCompleted=224629458031, 
D/ProfileInstaller(11244): Installing profile for com.example.jarvis_app
I/flutter (11244): [VOICE] Initialisierung: available=true
D/FlutterJNI(11244): Sending viewport metrics to the engine.
D/JARVIS_WS(11244): WebSocket verbunden
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/mple.jarvis_app(11244): userfaultfd: MOVE ioctl seems unsupported: Connection timed out
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
I/mple.jarvis_app(11244): Background concurrent mark compact GC freed 8036KB AllocSpace bytes, 4(76KB) LOS objects, 49% free, 2746KB/5493KB, paused 355us,45.030ms total 424.378ms
W/mple.jarvis_app(11244): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/base.apk' with 1 weak references
W/mple.jarvis_app(11244): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.arm64_v8a.apk' with 1 weak references
W/mple.jarvis_app(11244): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.de.apk' with 1 weak references
W/mple.jarvis_app(11244): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.xhdpi.apk' with 1 weak references
D/JARVIS_WAKEWORD(11244): Sprache erkannt
D/JARVIS_WAKEWORD(11244): Sprachende
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
D/JARVIS_WAKEWORD(11244): Sprache erkannt
D/JARVIS_WAKEWORD(11244): Sprachende
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Sprache erkannt
D/JARVIS_WAKEWORD(11244): Fehler: 7
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Sprache erkannt
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
D/JARVIS_WAKEWORD(11244): Sprache erkannt
D/JARVIS_WAKEWORD(11244): Sprachende
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
D/JARVIS_WAKEWORD(11244): Sprache erkannt
D/JARVIS_WAKEWORD(11244): Sprachende
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Sprache erkannt
D/JARVIS_WAKEWORD(11244): Fehler: 7
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
D/JARVIS_WAKEWORD(11244): Sprache erkannt
D/JARVIS_WAKEWORD(11244): Sprachende
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Fehler: 7
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Listening gestartet
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(11244): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(11244): Bereit für Wakeword
