; Inno Setup script for the Windows installer.
; Built by the release workflow, which passes the version and output folder:
;   ISCC /DAppVersion=1.0.5 /DSourceExe=<path to csd-klondike.exe> /O<out dir> csd-klondike.iss
; Per-user install by default (no admin prompt); the user may choose all-users.

#ifndef AppVersion
  #error Pass the version with /DAppVersion=x.y.z
#endif
#ifndef SourceExe
  #define SourceExe "..\..\dist\csd-klondike.exe"
#endif

#define AppName "CSD Klondike"

[Setup]
; Never change this GUID: Windows uses it to recognise upgrades and the uninstaller.
AppId={{38A3833F-C1C8-40CE-BF66-25DF81514155}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=CSD
AppPublisherURL=https://csd.ca
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
LicenseFile=..\..\LICENSE
SetupIconFile=app.ico
UninstallDisplayIcon={app}\csd-klondike.exe
OutputBaseFilename=csd-klondike-{#AppVersion}-windows-x86_64-setup
Compression=lzma2
SolidCompression=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop shortcut"; Flags: unchecked

[Files]
Source: "{#SourceExe}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\csd-klondike.exe"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\csd-klondike.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\csd-klondike.exe"; Description: "Launch {#AppName}"; Flags: nowait postinstall skipifsilent
