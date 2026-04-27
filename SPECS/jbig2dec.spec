Name:               jbig2dec
Version:            0.20
Release:            1%{?dist}
Summary:            JBIG2 image decoder
Summary(ru):        Декодер изображений JBIG2

License:            AGPL-3.0-or-later
URL:                https://jbig2dec.com
Source0:            https://github.com/ArtifexSoftware/jbig2dec/releases/download/%{version}/%{name}-%{version}.tar.gz

Packager:           NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:             NiceSOFT
Distribution:       NiceOS.Core
BugURL:             https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:            %{name}-libs = %{version}-%{release}

BuildRequires:       libpng-devel
BuildRequires:       libtool
BuildRequires:       make

%description
jbig2dec is a decoder implementation of the JBIG2 image compression format. It
is commonly used by applications that need to decode JBIG2-encoded monochrome
images (for example, in scanned documents and PDFs), where the format can
provide very high compression ratios.

%description -l ru
jbig2dec — реализация декодера формата сжатия изображений JBIG2. Часто
используется приложениями, которым нужно декодировать JBIG2-кодированные
монохромные изображения (например, в сканированных документах и PDF), где формат
может обеспечивать очень высокие коэффициенты сжатия.

%package libs
Summary:            Libraries for JBIG2 image decoding
Summary(ru):        Библиотеки для декодирования изображений JBIG2

%description -n %{name}-libs
This package provides the shared library for jbig2dec, used by applications
that integrate JBIG2 decoding support.

%description -l ru -n %{name}-libs
Пакет содержит разделяемую библиотеку jbig2dec, используемую приложениями для
интеграции поддержки декодирования JBIG2.

%package devel
Summary:            Development files and tools for the jbig2dec library
Summary(ru):        Файлы и инструменты разработки для библиотеки jbig2dec
Requires:           %{name}-libs = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains headers and other development files required to build
software against the jbig2dec library.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы и прочие компоненты, необходимые для сборки
программ, использующих библиотеку jbig2dec.

%prep
%autosetup

%build
autoreconf -fi
%configure --disable-static
%make_build

%install
%make_install

# RU: Удаляем .la, так как статические/псевдо-статические артефакты не поставляем.
# EN: Remove .la files; static/libtool artifacts are not shipped.
rm -f %{buildroot}%{_libdir}/*.la

%ldconfig_scriptlets -n %{name}-libs

%files
%license COPYING LICENSE
%doc CHANGES README
%{_bindir}/jbig2dec
%{_mandir}/man1/jbig2dec.1*

%files -n %{name}-devel
%doc CHANGES README
%{_includedir}/jbig2.h
%{_libdir}/libjbig2dec.so
%{_libdir}/pkgconfig/%{name}.pc

%files -n %{name}-libs
%doc CHANGES README
%{_libdir}/libjbig2dec.so.0*

%changelog
* Wed Jan 21 2026 NiceOS Team <niceos@ncsgp.ru> - 0.20-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
