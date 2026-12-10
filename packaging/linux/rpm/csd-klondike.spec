# Wraps the prebuilt PyInstaller binary; nothing is compiled here.
# Built by build-rpm.sh, which passes _version and _sourcedir.
%global debug_package %{nil}
%global __strip /bin/true
%global _build_id_links none
%global __os_install_post %{nil}

Name:           csd-klondike
Version:        %{_version}
Release:        1
Summary:        Classic Klondike solitaire card game
License:        GPL-3.0-only
URL:            https://csd.ca
BuildArch:      x86_64
AutoReqProv:    no
Requires:       openal-soft
Requires:       pulseaudio-libs

%description
CSD Klondike is a clean, lightweight implementation of the classic
Klondike solitaire card game for the desktop.

%install
install -Dm755 %{_sourcedir}/csd-klondike %{buildroot}%{_bindir}/csd-klondike
install -Dm644 %{_sourcedir}/ca.csd.klondike.desktop %{buildroot}%{_datadir}/applications/ca.csd.klondike.desktop
install -Dm644 %{_sourcedir}/ca.csd.klondike.metainfo.xml %{buildroot}%{_datadir}/metainfo/ca.csd.klondike.metainfo.xml
install -Dm644 %{_sourcedir}/ca.csd.klondike.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/ca.csd.klondike.png
install -Dm644 %{_sourcedir}/LICENSE %{buildroot}%{_licensedir}/%{name}/LICENSE

%files
%license %{_licensedir}/%{name}/LICENSE
%{_bindir}/csd-klondike
%{_datadir}/applications/ca.csd.klondike.desktop
%{_datadir}/metainfo/ca.csd.klondike.metainfo.xml
%{_datadir}/icons/hicolor/256x256/apps/ca.csd.klondike.png
