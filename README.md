PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app>flutter pub get
Resolving dependencies... (6.9s)
Downloading packages... (2.0s)
  clock 1.1.2 (1.1.3 available)
  code_assets 1.2.1 (2.2.0 available)
  crypto 3.0.7 (3.0.8 available)
  cupertino_icons 1.0.9 (2.0.0 available)
  dbus 0.7.14 (0.8.1 available)
  hooks 2.0.2 (2.2.0 available)
  jni 1.0.0 (1.2.1 available)
  jni_flutter 1.0.1 (1.1.0 available)
  matcher 0.12.19 (0.12.20 available)
  material_color_utilities 0.13.0 (0.13.1 available)
  meta 1.18.0 (1.19.0 available)
  objective_c 9.4.1 (9.6.4 available)
  package_config 2.2.0 (3.0.0 available)
  package_info_plus 10.2.0 (10.2.2 available)
  petitparser 7.0.2 (7.3.0 available)
  platform 3.1.6 (3.2.0 available)
  pub_semver 2.2.0 (2.2.1 available)
  record_use 0.6.0 (1.1.1 available)
  screen_brightness 2.1.11 (2.1.12 available)
  screen_brightness_android 2.1.6 (2.1.7 available)
  screen_brightness_ios 2.1.4 (2.1.5 available)
  speech_to_text 7.4.0 (7.5.0 available)
  speech_to_text_platform_interface 2.4.0 (2.5.0 available)
  stack_trace 1.12.1 (1.12.2 available)
  synchronized 3.4.1+1 (3.6.1+2 available)
  test_api 0.7.11 (0.7.16 available)
  uuid 4.6.0 (4.7.0 available)
  vector_math 2.2.0 (2.4.4 available)
  vm_service 15.2.0 (15.4.0 available)
  wakelock_plus 1.6.1 (1.8.2 available)
  wakelock_plus_platform_interface 1.5.1 (1.7.0 available)
  web 1.1.1 (1.1.2 available)
  win32 6.3.0 (6.4.0 available)
  xml 6.6.1 (7.2.0 available)
  yaml 3.1.3 (3.1.4 available)
Got dependencies!
35 packages have newer versions incompatible with dependency constraints.
Try `flutter pub outdated` for more information.
PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app> flutter analyze
Analyzing jarvis_app...                                                 

   info - Statements in a for should be enclosed in a block. Try wrapping the statement in a block -
          lib\features\jarvis\widgets\hud_overlay.dart:6:145 - curly_braces_in_flow_control_structures
   info - Don't invoke 'print' in production code. Try using a logging framework - lib\main.dart:44:7 - avoid_print
   info - Don't invoke 'print' in production code. Try using a logging framework - lib\main.dart:66:9 - avoid_print
   info - Don't invoke 'print' in production code. Try using a logging framework - lib\main.dart:72:9 - avoid_print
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

47 issues found. (ran in 8.1s)

PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app> flutter run    
Launching lib\main.dart on 25028RN03Y in debug mode...
WARNING: Your app uses the following plugins that apply Kotlin Gradle Plugin (KGP): flutter_tts, speech_to_text, wakelock_plus
Future versions of Flutter will fail to build if your app uses plugins that apply KGP.

Please check the changelogs of these plugins and upgrade to a version that supports Built-in Kotlin.
If no such version exists, report the issue to the plugin. If necessary, here is a guide on filing 
an issue against a plugin: https://docs.flutter.dev/release/breaking-changes/migrate-to-built-in-kotlin/for-app-developers#report-incompatible-kotlin-gradle-plugin-usage-to-plugin-authors

If you are a plugin author, please migrate your plugin to Built-in Kotlin using this guide: https://docs.flutter.dev/release/breaking-changes/migrate-to-built-in-kotlin/for-plugin-authors
Running Gradle task 'assembleDebug'...                             30,9s
√ Built build\app\outputs\flutter-apk\app-debug.apk
Installing build\app\outputs\flutter-apk\app-debug.apk...           7,4s
I/FlutterActivityAndFragmentDelegate(28055): If you are attempting to set --enable-dart-profiling via Intent extras to launch a Flutter component outside of using the Flutter CLI, note that support for setting engine flags on Android via Intent will soon be dropped; see https://github.com/flutter/flutter/issues/180686 for more information on this breaking change. To migrate, set --enable-dart-profiling or any other flags specified via Intent extras on the command line instead or see https://github.com/flutter/flutter/blob/main/docs/engine/Flutter-Android-Engine-Flags.md for alternative methods.
D/FlutterJNI(28055): Beginning load of flutter...
D/FlutterJNI(28055): flutter (null) was loaded normally!
I/flutter (28055): [IMPORTANT:flutter/shell/platform/android/android_context_vk_impeller.cc(62)] Using the Impeller rendering backend (Vulkan).
D/FlutterRenderer(28055): Width is zero. 0,0
Syncing files to device 25028RN03Y...                              173ms

Flutter run key commands.
r Hot reload. 
R Hot restart.
h List all available interactive commands.
d Detach (terminate "flutter run" but leave application running).
c Clear the screen
q Quit (terminate the application on the device).

A Dart VM Service on 25028RN03Y is available at: http://127.0.0.1:58020/nXiebDAC7vk=/
The Flutter DevTools debugger and profiler on 25028RN03Y is available at:
http://127.0.0.1:58020/nXiebDAC7vk=/devtools/?uri=ws://127.0.0.1:58020/nXiebDAC7vk=/ws
I/mple.jarvis_app(28055): Compiler allocated 4986KB to compile void android.view.ViewRootImpl.performTraversals()
D/FlutterRenderer(28055): Width is zero. 0,0
I/mple.jarvis_app(28055): hook_module_init libgui_unisoc_utils.so over, map size:3, library handle:0x7fb5f011417462fb
I/UnisocBufferQueueHelper(28055): Unisoc-Graphics: UnisocBufferQueueHelper create, this:0xb400007393721a20, size:88
I/mple.jarvis_app(28055): createUnisocBufferQueueHelperFactory success, get instance 0xb400007393721a20
I/mple.jarvis_app(28055): Unisoc-Graphics: UnisocFrameRecord create, this:0xb400007393637b40, size:296, enable:0
I/mple.jarvis_app(28055): createUnisocFrameRecordFactory success, get instance 0xb400007393637b40
D/FlutterJNI(28055): Sending viewport metrics to the engine.
W/libc    (28055): Access denied finding property "persist.vendor.gpu.fbc"
I/mali_gralloc(28055): Unisoc: get compress property: persist.vendor.gpu.fbc (1)
E/mali_gralloc(28055): Requested R8 format is not supported with this allocator. R8 format is only supported with the AIDL allocator
E/mali_gralloc(28055): ERROR: Unrecognized and/or unsupported format R8 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(28055): ERROR: Unrecognized and/or unsupported format RGBA_10101010 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(28055): Requested R8 format is not supported with this allocator. R8 format is only supported with the AIDL allocator
E/mali_gralloc(28055): ERROR: Unrecognized and/or unsupported format R8 and usage TEXTURE + RENDER + HWC
E/mali_gralloc(28055): ERROR: Unrecognized and/or unsupported format RGBA_10101010 and usage TEXTURE + RENDER + HWC
D/mali_gralloc(28055): register: id=23800000531, handle=0xb4000073f1062ec0, importpid=28055
W/libc    (28055): Access denied finding property "persist.vendor.gpu.ionmemtrack"
I/mali_gralloc(28055): initIonKernelMemtrack open devices:/dev/systemheap success, fd:211
D/mali_gralloc(28055): register: id=23800000531, handle=0xb4000073f1063240, importpid=28055
D/mali_gralloc(28055): unregister: id=23800000531, handle=0xb4000073f1063240, base=0x0, importpid=28055, clone_count=1
D/mali_gralloc(28055): register: id=23800000532, handle=0xb4000073f1063240, importpid=28055
D/mali_gralloc(28055): register: id=23800000532, handle=0xb4000073f1063320, importpid=28055
D/mali_gralloc(28055): unregister: id=23800000532, handle=0xb4000073f1063320, base=0x0, importpid=28055, clone_count=1
D/mali_gralloc(28055): register: id=23800000533, handle=0xb4000073f1063320, importpid=28055
D/mali_gralloc(28055): register: id=23800000533, handle=0xb4000073f1063400, importpid=28055
D/mali_gralloc(28055): unregister: id=23800000533, handle=0xb4000073f1063400, base=0x0, importpid=28055, clone_count=1
D/mali_gralloc(28055): register: id=23800000534, handle=0xb4000073f1063400, importpid=28055
D/mali_gralloc(28055): register: id=23800000534, handle=0xb4000073f10634e0, importpid=28055
D/mali_gralloc(28055): unregister: id=23800000534, handle=0xb4000073f10634e0, base=0x0, importpid=28055, clone_count=1
D/mali_gralloc(28055): register: id=23800000535, handle=0xb4000073f10634e0, importpid=28055
D/mali_gralloc(28055): register: id=23800000535, handle=0xb4000073f10635c0, importpid=28055
D/mali_gralloc(28055): unregister: id=23800000535, handle=0xb4000073f10635c0, base=0x0, importpid=28055, clone_count=1
W/DisplayEventDispatcher(28055): Vsync time out! vsyncScheduleDelay=328ms
W/Choreographer(28055): Already have a pending vsync event.  There should only be one at a time.
W/Choreographer(28055): Already have a pending vsync event.  There should only be one at a time.
D/JARVIS_WS(28055): Verbinde mit ws://192.168.178.47:1880/endpoint/ws/jarvis-router
D/JARVIS_WAKEWORD(28055): Listening gestartet
D/JARVIS_SERVICE(28055): Foreground Service läuft
I/Choreographer(28055): Skipped 60 frames!  The application may be doing too much work on its main thread.
D/JARVIS_WS(28055): WebSocket verbunden
I/Choreographer(28055): Skipped 37 frames!  The application may be doing too much work on its main thread.
D/mali_gralloc(28055): register: id=23800000536, handle=0xb4000073f1062980, importpid=28055
I/flutter (28055): [VOICE] Initialisierung: available=true
D/ProfileInstaller(28055): Installing profile for com.example.jarvis_app
D/FlutterJNI(28055): Sending viewport metrics to the engine.
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/mple.jarvis_app(28055): userfaultfd: MOVE ioctl seems unsupported: Connection timed out
D/JARVIS_WAKEWORD(28055): Fehler: 7
I/mple.jarvis_app(28055): Background concurrent mark compact GC freed 8392KB AllocSpace bytes, 4(76KB) LOS objects, 49% free, 2666KB/5332KB, paused 520us,6.286ms total 66.071ms
W/mple.jarvis_app(28055): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/base.apk' with 1 weak references
W/mple.jarvis_app(28055): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.arm64_v8a.apk' with 1 weak references
W/mple.jarvis_app(28055): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.de.apk' with 1 weak references
W/mple.jarvis_app(28055): ApkAssets: Deleting an ApkAssets object '<empty> and /data/app/~~TjXdEH3q9HRks-4X8bWE_Q==/com.google.android.tts-hn2Kxt4MFfW76q6IG4Zmhg==/split_config.xhdpi.apk' with 1 weak references
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
D/JARVIS_WAKEWORD(28055): Sprache erkannt
I/flutter (28055): [SPEECH OUTPUT] Modus geändert: nodeRedAudio
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Listening gestartet
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Bereit für Wakeword
D/JARVIS_WAKEWORD(28055): Sprache erkannt
D/JARVIS_WAKEWORD(28055): Sprachende
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}
D/JARVIS_WAKEWORD(28055): Fehler: 7
W/AidlConversionCppNdk(28055): aidl2legacy_AudioChannelLayout_audio_channel_mask_t: no legacy output audio_channel_mask_t found for AudioChannelLayout{layoutMask: 16}

