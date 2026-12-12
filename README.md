PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app>Test-Path "$env:LOCALAPPDATA\Android\sdk\platform-tools\adb.exe"
True
PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app>& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" devices
List of devices attached
863d005830483036345111808c3c6c  device

PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app>& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" shell dumpsys activity services com.example.jarvis_app
ACTIVITY MANAGER SERVICES (dumpsys activity services)
  User 0 active services:
  * ServiceRecord{b17c4e5 u0 com.example.jarvis_app/.JarvisForegroundService c:com.example.jarvis_app}
    intent={cmp=com.example.jarvis_app/.JarvisForegroundService}
    packageName=com.example.jarvis_app
    processName=com.example.jarvis_app
    targetSdkVersion=36
    baseDir=/data/app/~~ZkROgjXVJWkZwhFc6iOUdw==/com.example.jarvis_app-QcPQ6520sM-bMGja2HZ-ww==/base.apk
    dataDir=/data/user/0/com.example.jarvis_app
    app=ProcessRecord{1cff28d 18107:com.example.jarvis_app/u0a250}
    useNewWiuLogic_forCapabilities()=true
    useNewWiuLogic_forStart()=true
    useNewBfslLogic()=true
    mAllowWiu_noBinding=PROC_STATE_TOP
    mAllowWiu_inBindService=DENIED
    mAllowWiu_byBindings=DENIED
    getFgsAllowWiu_legacy=PROC_STATE_TOP
    getFgsAllowWiu_new=PROC_STATE_TOP
    getFgsAllowWiu_forStart=PROC_STATE_TOP
    getFgsAllowWiu_forCapabilities=PROC_STATE_TOP
    allowUiJobScheduling=true
    recentCallingPackage=com.example.jarvis_app
    recentCallingUid=10250
    mAllowStart_noBinding=PROC_STATE_TOP
    mAllowStart_inBindService=DENIED
    mAllowStart_byBindings=DENIED
    getFgsAllowStart_legacy=PROC_STATE_TOP
    getFgsAllowStart_new=PROC_STATE_TOP
    getFgsAllowStart=PROC_STATE_TOP
    startForegroundCount=1
    infoAllowStartForeground=[callingPackage: com.example.jarvis_app; callingUid: 10250; uidState: TOP ; uidBFSL: [BFSL]; intent: Intent { cmp=com.example.jarvis_app/.JarvisForegroundService }; code:PROC_STATE_TOP; tempAllowListReason:<null>; targetSdkVersion:36; callerTargetSdkVersion:36; startForegroundCount:0; bindFromPackage:null: isBindService:false]
    isForeground=true foregroundId=1001 types=0x00000001 foregroundNoti=Notification(channel=jarvis_runtime_channel shortcut=null contentView=null vibrate=null sound=null defaults=0 flags=FOREGROUND_SERVICE color=0x00000000 vis=PRIVATE)
    createTime=-9m30s887ms startingBgTimeout=--
    lastActivity=-9m30s885ms restartTime=-9m30s885ms createdFromFg=true
    startRequested=true delayedStop=false stopIfKilled=false callStart=true lastStartId=1
 startCommandResult=1
PS D:\Users\Michael\Dokumente\16_AppDev\jarvis_app>& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" logcat -s JARVIS_WS:D JARVIS_EVENT:D JARVIS_SERVICE:D '*:S'
