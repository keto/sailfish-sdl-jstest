Name: sdl-jstest
Version: 0.3.0~dev1
Release: 1
Summary: Simple SDL joystick test application for the console

License: GPLv3
URL: https://github.com/Grumbel/sdl-jstest
Source0: %{name}-%{version}.tar.gz

BuildRequires: cmake
BuildRequires: pkgconfig(sdl2)
BuildRequires: pkgconfig(ncurses)

%description
%{summary}.


%package docs
BuildArch: noarch
Summary: Documentation for %{name}

%description docs
%{summary}.


%prep
%autosetup -n %{name}-%{version}/upstream


%build
%cmake -DBUILD_SDL_JSTEST=off -DBUILD_SDL3_JSTEST=off -DBUILD_TESTS=off
%cmake_build


%install
%cmake_install

rm %{buildroot}%{_desktopdir}/sdl2-jstest.desktop
rm %{buildroot}%{_iconsscaldir}/sdl2-jstest.svg


%files
%license LICENSES/GPL-3.0-or-later.txt
%{_bindir}/sdl2-jstest
%{_datadir}/%{name}


%files docs
%doc README.md
%{_mandir}//man1/sdl2-jstest.1.gz
