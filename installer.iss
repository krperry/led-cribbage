; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{3451374E-6A71-53AC-AB18-FE3F93F47287}
AppName=LED Cribbage
AppVersion={#AppVersion}
AppVerName=LED Cribbage {#AppVersion}
DefaultDirName={autopf}\LED Cribbage
DefaultGroupName=LED Cribbage
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDCribbageSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDCribbage.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDCribbage\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Cribbage"; Filename: "{app}\LEDCribbage.exe"
Name: "{autodesktop}\LED Cribbage"; Filename: "{app}\LEDCribbage.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDCribbage.exe"; Description: "&Play LED Cribbage now"; Flags: nowait postinstall skipifsilent
