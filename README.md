PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app>flutter analyze
Analyzing jarvis_app...                                                 

   info - Statements in a for should be enclosed in a block. Try wrapping the statement in a block -
          lib\features\jarvis\widgets\hud_overlay.dart:6:145 - curly_braces_in_flow_control_structures
   info - Don't invoke 'print' in production code. Try using a logging framework - lib\main.dart:43:7 - avoid_print
   info - Don't invoke 'print' in production code. Try using a logging framework - lib\main.dart:61:9 - avoid_print
   info - Don't invoke 'print' in production code. Try using a logging framework - lib\main.dart:67:9 - avoid_print
  error - Target of URI doesn't exist: 'package:flutter_tts/flutter_tts.dart'. Try creating the file referenced by the URI, or
         try using a URI for a file that does exist - lib\services\audio_service.dart:2:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'package:just_audio/just_audio.dart'. Try creating the file referenced by the URI, or
         try using a URI for a file that does exist - lib\services\audio_service.dart:3:8 - uri_does_not_exist
  error - Undefined class 'FlutterTts'. Try changing the name to the name of an existing class, or creating a class with the
         name 'FlutterTts' - lib\services\audio_service.dart:6:16 - undefined_class
  error - The method 'FlutterTts' isn't defined for the type 'AudioService'. Try correcting the name to the name of an
         existing method, or defining a method named 'FlutterTts' - lib\services\audio_service.dart:6:34 - undefined_method
  error - Undefined class 'AudioPlayer'. Try changing the name to the name of an existing class, or creating a class with the
         name 'AudioPlayer' - lib\services\audio_service.dart:7:16 - undefined_class
  error - The method 'AudioPlayer' isn't defined for the type 'AudioService'. Try correcting the name to the name of an
         existing method, or defining a method named 'AudioPlayer' - lib\services\audio_service.dart:7:38 - undefined_method
  error - Target of URI doesn't exist: 'package:wakelock_plus/wakelock_plus.dart'. Try creating the file referenced by the
         URI, or try using a URI for a file that does exist - lib\services\device_wake_service.dart:1:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'package:screen_brightness/screen_brightness.dart'. Try creating the file referenced by
         the URI, or try using a URI for a file that does exist - lib\services\device_wake_service.dart:2:8 -
         uri_does_not_exist
  error - Undefined name 'WakelockPlus'. Try correcting the name to one that is defined, or defining the name -
         lib\services\device_wake_service.dart:7:13 - undefined_identifier
  error - The method 'ScreenBrightness' isn't defined for the type 'DeviceWakeService'. Try correcting the name to the name of
         an existing method, or defining a method named 'ScreenBrightness' - lib\services\device_wake_service.dart:8:13 -
         undefined_method
   info - Statements in an if should be enclosed in a block. Try wrapping the statement in a block -
          lib\services\jarvis_external_trigger_service.dart:63:56 - curly_braces_in_flow_control_structures
  error - Target of URI doesn't exist: 'package:flutter_tts/flutter_tts.dart'. Try creating the file referenced by the URI, or
         try using a URI for a file that does exist - lib\services\thinking_feedback_service.dart:5:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'package:just_audio/just_audio.dart'. Try creating the file referenced by the URI, or
         try using a URI for a file that does exist - lib\services\thinking_feedback_service.dart:6:8 - uri_does_not_exist
  error - Undefined class 'FlutterTts'. Try changing the name to the name of an existing class, or creating a class with the
         name 'FlutterTts' - lib\services\thinking_feedback_service.dart:25:9 - undefined_class
  error - The method 'FlutterTts' isn't defined for the type 'ThinkingFeedbackService'. Try correcting the name to the name of
         an existing method, or defining a method named 'FlutterTts' - lib\services\thinking_feedback_service.dart:25:27 -
         undefined_method
  error - Undefined class 'AudioPlayer'. Try changing the name to the name of an existing class, or creating a class with the
         name 'AudioPlayer' - lib\services\thinking_feedback_service.dart:26:9 - undefined_class
  error - The method 'AudioPlayer' isn't defined for the type 'ThinkingFeedbackService'. Try correcting the name to the name
         of an existing method, or defining a method named 'AudioPlayer' - lib\services\thinking_feedback_service.dart:26:31 -
         undefined_method
  error - Target of URI doesn't exist: 'package:speech_to_text/speech_to_text.dart'. Try creating the file referenced by the
         URI, or try using a URI for a file that does exist - lib\services\voice_service.dart:2:8 - uri_does_not_exist
  error - Undefined class 'SpeechToText'. Try changing the name to the name of an existing class, or creating a class with the
         name 'SpeechToText' - lib\services\voice_service.dart:5:9 - undefined_class
  error - The method 'SpeechToText' isn't defined for the type 'VoiceService'. Try correcting the name to the name of an
         existing method, or defining a method named 'SpeechToText' - lib\services\voice_service.dart:5:32 - undefined_method
  error - Undefined name 'ListenMode'. Try correcting the name to one that is defined, or defining the name -
         lib\services\voice_service.dart:50:21 - undefined_identifier
  error - Target of URI doesn't exist: 'features/jarvis/ui/home_screen.dart'. Try creating the file referenced by the URI, or
         try using a URI for a file that does exist - main.dart:4:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'features/jarvis/logic/jarvis_controller.dart'. Try creating the file referenced by the
         URI, or try using a URI for a file that does exist - main.dart:5:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'services/home_assistant_service.dart'. Try creating the file referenced by the URI, or
         try using a URI for a file that does exist - main.dart:7:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'services/real_home_assistant_service.dart'. Try creating the file referenced by the
         URI, or try using a URI for a file that does exist - main.dart:8:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'services/jarvis_background_bridge.dart'. Try creating the file referenced by the URI,
         or try using a URI for a file that does exist - main.dart:9:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'services/device_wake_service.dart'. Try creating the file referenced by the URI, or
         try using a URI for a file that does exist - main.dart:10:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'services/jarvis_wakeword_bus.dart'. Try creating the file referenced by the URI, or
         try using a URI for a file that does exist - main.dart:11:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'core/constants.dart'. Try creating the file referenced by the URI, or try using a URI
         for a file that does exist - main.dart:13:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'core/theme.dart'. Try creating the file referenced by the URI, or try using a URI for
         a file that does exist - main.dart:14:8 - uri_does_not_exist
  error - Target of URI doesn't exist: 'core/ha_response.dart'. Try creating the file referenced by the URI, or try using a
         URI for a file that does exist - main.dart:15:8 - uri_does_not_exist
  error - Undefined class 'HomeAssistantService'. Try changing the name to the name of an existing class, or creating a class
         with the name 'HomeAssistantService' - main.dart:24:9 - undefined_class
  error - The function 'RealHomeAssistantService' isn't defined. Try importing the library that defines
         'RealHomeAssistantService', correcting the name to the name of an existing function, or defining a function named
         'RealHomeAssistantService' - main.dart:25:7 - undefined_function
  error - Undefined name 'NodeRedConfig'. Try correcting the name to one that is defined, or defining the name -
         main.dart:26:18 - undefined_identifier
  error - The function 'JarvisController' isn't defined. Try importing the library that defines 'JarvisController', correcting
         the name to the name of an existing function, or defining a function named 'JarvisController' - main.dart:38:22 -
         undefined_function
  error - Undefined name 'JarvisBackgroundBridge'. Try correcting the name to one that is defined, or defining the name -
         main.dart:42:3 - undefined_identifier
  error - Undefined name 'HaResponse'. Try correcting the name to one that is defined, or defining the name - main.dart:53:13
         - undefined_identifier
  error - Undefined name 'DeviceWakeService'. Try correcting the name to one that is defined, or defining the name -
         main.dart:55:15 - undefined_identifier
  error - Undefined name 'DeviceWakeService'. Try correcting the name to one that is defined, or defining the name -
         main.dart:71:13 - undefined_identifier
  error - Undefined name 'JarvisWakewordBus'. Try correcting the name to one that is defined, or defining the name -
         main.dart:73:7 - undefined_identifier
  error - Undefined class 'JarvisController'. Try changing the name to the name of an existing class, or creating a class with
         the name 'JarvisController' - main.dart:85:9 - undefined_class
  error - Undefined name 'JarvisTheme'. Try correcting the name to one that is defined, or defining the name - main.dart:96:14
         - undefined_identifier
  error - The method 'HomeScreen' isn't defined for the type 'JarvisApp'. Try correcting the name to the name of an existing
         method, or defining a method named 'HomeScreen' - main.dart:97:13 - undefined_method
  error - The name 'MyApp' isn't a class. Try correcting the name to match an existing class - test\widget_test.dart:16:35 -
         creation_with_non_type

48 issues found. (ran in 6.8s)

PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app> flutter run    
Launching lib\main.dart on 25028RN03Y in debug mode...
WARNING: Your app uses the following plugins that apply Kotlin Gradle Plugin (KGP): flutter_tts, speech_to_text, wakelock_plus
Future versions of Flutter will fail to build if your app uses plugins that apply KGP.

Please check the changelogs of these plugins and upgrade to a version that supports Built-in Kotlin.
If no such version exists, report the issue to the plugin. If necessary, here is a guide on filing 
an issue against a plugin: https://docs.flutter.dev/release/breaking-changes/migrate-to-built-in-kotlin/for-app-developers#report-incompatible-kotlin-gradle-plugin-usage-to-plugin-authors

If you are a plugin author, please migrate your plugin to Built-in Kotlin using this guide: https://docs.flutter.dev/release/breaking-changes/migrate-to-built-in-kotlin/for-plugin-authors
Running Gradle task 'assembleDebug'...                             30,3s
√ Built build\app\outputs\flutter-apk\app-debug.apk
Installing build\app\outputs\flutter-apk\app-debug.apk...          12,6s
I/FlutterActivityAndFragmentDelegate(19424): If you are attempting to set --enable-dart-profiling via Intent extras to launch a Flutter component outside of using the Flutter CLI, note that support for setting engine flags on Android via Intent will soon be dropped; see https://github.com/flutter/flutter/issues/180686 for more information on this breaking change. To migrate, set --enable-dart-profiling or any other flags specified via Intent extras on the command line instead or see https://github.com/flutter/flutter/blob/main/docs/engine/Flutter-Android-Engine-Flags.md for alternative methods.
D/FlutterJNI(19424): Beginning load of flutter...
D/FlutterJNI(19424): flutter (null) was loaded normally!
I/flutter (19424): [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
D/FlutterRenderer(19424): Width is zero. 0,0
I/TextToSpeech(19424): Setting up the connection to TTS engine...
Syncing files to device 25028RN03Y...                              221ms

Flutter run key commands.
r Hot reload. 
R Hot restart.
h List all available interactive commands.
d Detach (terminate "flutter run" but leave application running).
c Clear the screen
q Quit (terminate the application on the device).

A Dart VM Service on 25028RN03Y is available at: http://127.0.0.1:50939/RuZbC2PT7Dk=/
The Flutter DevTools debugger and profiler on 25028RN03Y is available at:
http://127.0.0.1:50939/RuZbC2PT7Dk=/devtools/?uri=ws://127.0.0.1:50939/RuZbC2PT7Dk=/ws
I/flutter (19424): [JARVIS WS] Connected
I/Choreographer(19424): Skipped 405 frames!  The application may be doing too much work on its main thread.
I/mple.jarvis_app(19424): Compiler allocated 4986KB to compile void android.view.ViewRootImpl.performTraversals()
D/FlutterRenderer(19424): Width is zero. 0,0
I/mple.jarvis_app(19424): hook_module_init libgui_unisoc_utils.so over, map size:3, library handle:0xc3dcb76614e55ce9
I/UnisocBufferQueueHelper(19424): Unisoc-Graphics: UnisocBufferQueueHelper create, this:0xb4000073ea486900, size:88
I/mple.jarvis_app(19424): createUnisocBufferQueueHelperFactory success, get instance 0xb4000073ea486900
I/mple.jarvis_app(19424): Unisoc-Graphics: UnisocFrameRecord create, this:0xb400007392650dc0, size:296, enable:0
I/mple.jarvis_app(19424): createUnisocFrameRecordFactory success, get instance 0xb400007392650dc0
D/FlutterJNI(19424): Sending viewport metrics to the engine.
W/libc    (19424): Access denied finding property "persist.vendor.gpu.fbc"
I/mali_gralloc(19424): Unisoc: get compress property: persist.vendor.gpu.fbc (1)
E/mali_gralloc(19424): Requested R8 format is not supported with this allocator. R8 format is only supported with the AIDL allocator
E/mali_gralloc(19424): ERROR: Unrecognized and/or unsupported format R8 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(19424): ERROR: Unrecognized and/or unsupported format RGBA_10101010 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(19424): Requested R8 format is not supported with this allocator. R8 format is only supported with the AIDL allocator
E/mali_gralloc(19424): ERROR: Unrecognized and/or unsupported format R8 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(19424): ERROR: Unrecognized and/or unsupported format RGBA_10101010 and usage TEXTURE + RENDER + HWC
D/mali_gralloc(19424): register: id=238000001c3, handle=0xb4000073f0f06160, importpid=19424
W/libc    (19424): Access denied finding property "persist.vendor.gpu.ionmemtrack"
I/mali_gralloc(19424): initIonKernelMemtrack open devices:/dev/systemheap success, fd:212
D/mali_gralloc(19424): register: id=238000001c3, handle=0xb4000073f0f064e0, importpid=19424
D/mali_gralloc(19424): unregister: id=238000001c3, handle=0xb4000073f0f064e0, base=0x0, importpid=19424, clone_count=1
D/mali_gralloc(19424): register: id=238000001c4, handle=0xb4000073f0f064e0, importpid=19424
D/mali_gralloc(19424): register: id=238000001c4, handle=0xb4000073f0f065c0, importpid=19424
D/mali_gralloc(19424): unregister: id=238000001c4, handle=0xb4000073f0f065c0, base=0x0, importpid=19424, clone_count=1
D/mali_gralloc(19424): register: id=238000001c5, handle=0xb4000073f0f065c0, importpid=19424
D/mali_gralloc(19424): register: id=238000001c5, handle=0xb4000073f0f066a0, importpid=19424
D/mali_gralloc(19424): unregister: id=238000001c5, handle=0xb4000073f0f066a0, base=0x0, importpid=19424, clone_count=1
D/mali_gralloc(19424): register: id=238000001c6, handle=0xb4000073f0f066a0, importpid=19424
D/mali_gralloc(19424): register: id=238000001c6, handle=0xb4000073f0f06780, importpid=19424
D/mali_gralloc(19424): unregister: id=238000001c6, handle=0xb4000073f0f06780, base=0x0, importpid=19424, clone_count=1
D/mali_gralloc(19424): register: id=238000001c7, handle=0xb4000073f0f06780, importpid=19424
D/mali_gralloc(19424): register: id=238000001c7, handle=0xb4000073f0f06860, importpid=19424
D/mali_gralloc(19424): unregister: id=238000001c7, handle=0xb4000073f0f06860, base=0x0, importpid=19424, clone_count=1
D/JARVIS_WS(19424): Verbinde mit ws://192.168.178.47:1880/endpoint/ws/jarvis-router
D/JARVIS_WAKEWORD(19424): RECORD_AUDIO Permission fehlt
D/JARVIS_WS(19424): WebSocket verbunden
D/JARVIS_SERVICE(19424): Foreground Service läuft
W/mple.jarvis_app(19424): userfaultfd: MOVE ioctl seems unsupported: Try again
I/mple.jarvis_app(19424): Background concurrent mark compact GC freed 8080KB AllocSpace bytes, 4(76KB) LOS objects, 49% free, 2562KB/5124KB, paused 486us,11.711ms total 73.787ms
W/mple.jarvis_app(19424): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/base.apk' with 1 weak references
W/mple.jarvis_app(19424): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.arm64_v8a.apk' with 1 weak references
W/mple.jarvis_app(19424): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.de.apk' with 1 weak references
W/mple.jarvis_app(19424): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.xhdpi.apk' with 1 weak references
I/Choreographer(19424): Skipped 157 frames!  The application may be doing too much work on its main thread.
D/mali_gralloc(19424): register: id=238000001c8, handle=0xb4000073edb82740, importpid=19424
I/flutter (19424): [JARVIS] Lifecycle: AppLifecycleState.inactive
I/HWUI    (19424): Davey! duration=2736ms; Flags=1, FrameTimelineVsyncId=218558, IntendedVsync=1964038492034, Vsync=1966656134979, InputEventId=0, HandleInputStart=1966671211361, AnimationStart=1966671216130, PerformTraversalsStart=1966671219169, DrawStart=1966680131092, FrameDeadline=1964055158701, FrameInterval=1966670529130, FrameStartTime=16672885, SyncQueued=1966688214861, SyncStart=1966688320899, IssueDrawCommandsStart=1966690010745, SwapBuffers=1966774181861, FrameCompleted=1966775332438, DequeueBufferDuration=5235385, QueueBufferDuration=801192, GpuCompleted=1966775332438, SwapBuffersCompleted=1966775155745, DisplayPresentTime=8449162354996705125, CommandSubmissionCompleted=1966774181861, 
D/FlutterJNI(19424): Sending viewport metrics to the engine.
D/ProfileInstaller(19424): Installing profile for com.example.jarvis_app
I/flutter (19424): [VOICE] Initialisierung: available=true
I/flutter (19424): [JARVIS] Lifecycle: AppLifecycleState.resumed
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
I/flutter (19424): [SPEECH OUTPUT] Modus geändert: nodeRedAudio
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/ActivityThread(19424): Package [com.android.chrome] reported as REPLACED, but missing application info. Assuming REMOVED.
D/ActivityThread(19424): Package [com.android.chrome] reported as REPLACED, but missing application info. Assuming REMOVED.
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/JARVIS_WS(19424): WebSocket Fehler: null
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WS(19424): Verbinde mit ws://192.168.178.47:1880/endpoint/ws/jarvis-router
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
I/flutter (19424): [JARVIS WS] Connected
D/JARVIS_WS(19424): WebSocket verbunden
D/JARVIS_WAKEWORD(19424): Sprache erkannt
D/JARVIS_WAKEWORD(19424): Sprachende
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/ActivityThread(19424): Package [com.google.android.inputmethod.latin] reported as REPLACED, but missing application info. Assuming REMOVED.
D/ActivityThread(19424): Package [com.google.android.inputmethod.latin] reported as REPLACED, but missing application info. Assuming REMOVED.
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
I/mple.jarvis_app(19424): NativeAlloc concurrent mark compact GC freed 2166KB AllocSpace bytes, 0(0B) LOS objects, 49% free, 2734KB/5468KB, paused 615us,13.160ms total 135.094ms
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/JARVIS_WAKEWORD(19424): Sprache erkannt
D/JARVIS_WAKEWORD(19424): Sprachende
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Sprache erkannt
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/ActivityThread(19424): Package [com.google.android.calendar] reported as REPLACED, but missing application info. Assuming REMOVED.
D/ActivityThread(19424): Package [com.google.android.calendar] reported as REPLACED, but missing application info. Assuming REMOVED.
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/JARVIS_WAKEWORD(19424): Fehler: 2
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/ActivityThread(19424): Package [com.google.android.apps.nbu.files] reported as REPLACED, but missing application info. Assuming REMOVED.
D/ActivityThread(19424): Package [com.google.android.apps.nbu.files] reported as REPLACED, but missing application info. Assuming REMOVED.
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/JARVIS_WAKEWORD(19424): Sprache erkannt
D/JARVIS_WAKEWORD(19424): Sprachende
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Sprache erkannt
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/JARVIS_WAKEWORD(19424): Sprache erkannt
D/JARVIS_WAKEWORD(19424): Sprachende
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/JARVIS_WAKEWORD(19424): Sprache erkannt
D/JARVIS_WAKEWORD(19424): Sprachende
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Fehler: 7
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/JARVIS_WAKEWORD(19424): Fehler: 2
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Listening gestartet
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(19424): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(19424): Bereit für Wakeword
D/JARVIS_WAKEWORD(19424): Sprache erkannt

