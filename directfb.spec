%define oname DirectFB
%define api 1.7
%define major 7
%define libdirectfb %mklibname %{name} %{api} %{major}
%define libdirect %mklibname direct %{api} %{major}
%define libppdfb %mklibname ++dfb %{api} %{major}
%define libfusion %mklibname fusion %{api} %{major}
%define libfusiondale %mklibname fusiondale %{api} %{major}
%define libfusionsound %mklibname fusionsound %{api} %{major}
%define libuniquewm %mklibname uniquewm %{api} %{major}
%define libdivine %mklibname divine %{api} %{major}
%define libsawman %mklibname sawman %{api} %{major}
%define libdavinci %mklibname davinci_cx64 0
%define devname %mklibname %{name} %{api} -d

# Multiple applications support
# Requires fusion kernel module
%define build_multi	0
# The x11 input driver calls dfb_x11_update_screen in the x11 system module.
# Those symbols are resolved when both modules are loaded.
%global _disable_ld_no_undefined 1
%{?_without_multi: %{expand: %%global build_multi 0}}
%{?_with_multi: %{expand: %%global build_multi 1}}

%define Werror_cflags %nil

Summary:	Hardware graphics acceleration library
Name:		directfb
Version:	1.7.7
Release:	8
License:	LGPLv2+
Group:		System/Libraries
URL:		https://github.com/deniskropp/DirectFB
# Do not use source archive from github because it lack of flux and almost no one packge it. Use tarball instead.
# Looks like directfb website is no longer owned by original developers, so use latest tarball from other safe place sources.buildroot.net
#Source0:	https://github.com/deniskropp/DirectFB/archive/DIRECTFB_%{oversion}/%{oname}-DIRECTFB_%{oversion}.tar.gz
Source0:	http://sources.buildroot.net/%{oname}-%{version}.tar.gz
# from Debian
Patch0:		03_link_static_sysfs.patch
Patch1:		DirectFB-1.6.1-link-static-ar.patch
# Explicitly link with -lm. Was failing only on x86_64, but not on i586,
# apparently because -O3 was generating code to bypass libm on i586.
Patch3:		DirectFB-1.2.7-sincos-x86_64.patch
# remove common linkage of x11 system and x11 input driver
# it makes directfb segfault
# (this is a workaround, not a proper upstreamable fix)
Patch4:		DirectFB-1.4.2-x11-linkage.patch
# from Debian #401296, 93_fix_unicode_key_handling.patch
Patch6:		DirectFB-1.4.2-unicode.patch
Patch7:		DirectFB-1.7.3-svg-includedir.patch
Patch8:		DirectFB-1.6.1-zlib.patch
Patch9:		DirectFB-missing.patch
Patch10:	DirectFB-1.6.1-gcc-atomics-on-arm.patch
Patch11:	DirectFB-1.6.3-atomic-fix-compiler-error-when-building-for-thumb2.patch
Patch12:	DirectFB-ffmpeg.patch
Patch13:	DirectFB-1.7.4-uniquewm-compile-fixes.patch
Patch14:	directfb-1.7.6-compile.patch

Conflicts:	%mklibname directfb -d < 1.7


BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	pkgconfig(bzip2)
BuildRequires:	pkgconfig(libjpeg)
BuildRequires:	pkgconfig(libmng)
BuildRequires:	sysfsutils-devel
BuildRequires:	pkgconfig(egl)
BuildRequires:	pkgconfig(gl)
BuildRequires:	pkgconfig(libdrm)
BuildRequires:	pkgconfig(freetype2)
BuildRequires:	pkgconfig(gbm)
BuildRequires:	pkgconfig(glesv2)
BuildRequires:	pkgconfig(gstreamer-app-1.0)
BuildRequires:	pkgconfig(alsa)
BuildRequires:	pkgconfig(vorbisfile)
BuildRequires:	pkgconfig(mad)
BuildRequires:	pkgconfig(libcddb)
BuildRequires:	pkgconfig(jasper)
BuildRequires:	pkgconfig(libdrm)
#BuildRequires:	pkgconfig(libkms)
BuildRequires:	pkgconfig(libpng)
BuildRequires:	pkgconfig(libsvg-cairo)
BuildRequires:	pkgconfig(libtiff-4)
BuildRequires:	pkgconfig(libvncserver)
#BuildRequires:	pkgconfig(swfdec-0.8)
BuildRequires:	pkgconfig(tslib)
BuildRequires:	pkgconfig(vdpau)
BuildRequires:	pkgconfig(x11)
BuildRequires:	pkgconfig(xext)
BuildRequires:	pkgconfig(xproto)
BuildRequires:	pkgconfig(zlib)
BuildRequires:	pkgconfig(libwebp)
%if %{build_multi}
BuildRequires:	fusion-devel >= 3.0
%endif

%description
DirectFB hardware graphics acceleration - libraries.

%package -n %{libdirectfb}
Summary:	Shared library part of %{oname}
Group:		System/Libraries

%description -n %{libdirectfb}
DirectFB hardware graphics acceleration - libraries.

This package contains the %{oname} shared library and interface modules.
It's required for running apps based on %{oname}.


%package -n	%{libdirect}
Summary:	The direct library, a part of directfb
Group:		System/Libraries

%description -n	%{libdirect}
The direct library, a part of directfb

%package -n	%{libuniquewm}
Summary:	The uniquewm library, a part of directfb
Group:		System/Libraries

%description -n	%{libuniquewm}
The fusion library, a part of directfb

%package -n	%{libppdfb}
Summary:	The ++dfb library, a part of directfb
Group:		System/Libraries

%description -n	%{libppdfb}
The ++dfb library, a part of directfb

%package -n	%{libfusion}
Summary:	The fusion library, a part of directfb
Group:		System/Libraries

%description -n	%{libfusion}
The fusion library, a part of directfb

%package -n	%{libfusiondale}
Summary:	The fusiondale library, a part of directfb
Group:		System/Libraries

%description -n	%{libfusiondale}
The fusiondale library, a part of directfb

%package -n	%{libfusionsound}
Summary:	The fusionsound library, a part of directfb
Group:		System/Libraries

%description -n	%{libfusionsound}
The fusionsound library, a part of directfb

%package -n	%{libdivine}
Summary:	The divine library, a part of directfb
Group:		System/Libraries

%description -n	%{libdivine}
The divine library, a part of directfb

%package -n	%{libsawman}
Summary:	The sawman library, a part of directfb
Group:		System/Libraries

%description -n	%{libsawman}
The sawman library, a part of directfb

%package -n	%{libdavinci}
Summary:	The davinci library, a part of directfb
Group:		System/Libraries

%description -n	%{libdavinci}
The davinci library, a part of directfb

%package -n %{devname}
Group:		Development/C
Summary:	Header files for compiling DirectFB applications
Requires:	%{libdirectfb} = %{version}-%{release}
Provides:	%{name}-devel = %{version}-%{release}

%description -n %{devname}
DirectFB header files for building applications based on %{oname}.

%package doc
Summary:	DirectFB - documentation
Group:		Books/Computer books

%description doc
DirectFB documentation and examples.

%prep
%setup -qn %{oname}-%{version}
%patch 0 -p1 -b .sysfs~
%patch 1 -p1 -b .link-static-ar~
%patch 3 -p1
%patch 4 -p1 -b .x11-linkage~
%patch 6 -p1 -b .unicode~
%patch 7 -p1 -b .svgdir~
%patch 8 -p1 -b .zlib~
%patch 9 -p1
%patch 10 -p1 -b .atomic~
%patch 11 -p1 -b .thumb~
%patch 12 -p1 -b .ffmpeg~
%patch 13 -p1 -b .uniquewm~
%patch 14 -p1 -b .compile~

#A reminder of what not to do to include files....
# Needed for Qt 5 as of Qt 5.0.1:
#sed -e '/define __typeof/d' -i lib/direct/os/linux/glibc/types.h
#find . -name "*.h" |xargs sed -i -e 's,__typeof__,typeof,g'

# libstdc++ requires the set comparator to be const.
sed -i 's/operator()( *Task *\*t1, *Task *\*t2 *)/operator()( Task *t1, Task *t2 ) const/' src/core/TaskManager.h

# CoreLayerRegion no longer carries a context pointer. test_foo is not installed.
sed -i \
	-e '/D_ASSERT( region->context != NULL );/d' \
	-e '/dfb_layer_context_lock( region->context );/d' \
	-e '/dfb_layer_context_unlock( region->context );/d' \
	wm/unique/test_foo.c

autoreconf -if

%build
# gcc rejects int-to-pointer returns and mismatched function pointers
# even when -w is set. The old gfxdrivers predate the FlipRegion arguments.
%global optflags %{optflags} -Ofast -w -Wno-int-conversion -Wno-incompatible-pointer-types

export CC=gcc
export CXX=g++

%configure \
	--disable-maintainer-mode \
	--enable-shared \
	--disable-fast-install \
	--disable-debug \
	--enable-zlib \
	--enable-x11 \
	--enable-x11vdpau \
	--enable-text \
	--enable-gettid \
	--enable-network \
	--enable-dynload \
	--enable-multicore \
	--enable-divine \
	--disable-one \
	--disable-voodoo \
	--disable-pure-voodoo \
	--enable-fusionsound \
	--enable-fusiondale \
	--enable-fs-ieee-floats \
	--enable-unique \
	--enable-sawman \
	--disable-pvr2d \
	--disable-egl \
	--enable-idirectfbgl-egl \
	--enable-devmem \
	--enable-fbdev \
	--enable-sdl \
	--enable-vnc \
	--disable-mesa \
	--enable-drmkms \
	--enable-jpeg \
	--enable-zlib \
	--enable-mng \
	--enable-gstreamer \
	--enable-gif \
	--enable-tiff \
	--enable-imlib2 \
	--enable-pnm \
	--enable-svg \
	--enable-mpeg2 \
	--enable-bmp \
	--enable-jpeg2000 \
	--enable-openquicktime \
	--enable-avifile \
	--enable-libmpeg3 \
	--enable-flash \
	--enable-xine \
	--enable-xine-vdpau \
	--disable-swfdec \
	--enable-ffmpeg \
	--enable-freetype \
	--enable-video4linux2 \
	--enable-webp \
	--enable-linotype \
	--with-fs-drivers=all \
	--with-timidity \
	--with-wave \
	--with-vorbis \
	--with-mad \
	--with-cdda \
	--with-gfxdrivers=all \
	--with-inputdrivers=all \
	--with-smooth-scaling \
	--with-dither-rgb16=advanced \
	--with-dither=advanced \
%ifarch %{ix86}
	--disable-mmx \
	--disable-sse \
%endif
%if %build_multi
	--enable-multi
%else
	--disable-multi
%endif

%make_build LIBS="-lbz2 -ldl -pthread -lpthread"

%install
%make_install

%files
%ifarch %{arm}
%{_bindir}/c64xdump
%endif
%{_bindir}/dfb*
%{_bindir}/directfb*
%{_bindir}/mkd*
%{_bindir}/pxa3xx_dump
%{_bindir}/fddump
%{_bindir}/fdmaster
%{_bindir}/fsdump
%{_bindir}/fsmaster
%{_bindir}/fsplay
%{_bindir}/fsvolume
%{_bindir}/spooky
%{_bindir}/swmdump
%{_bindir}/uwmdump
%{_datadir}/%{name}-%{version}
%{_libdir}/%{name}-%{api}-%{major}

%files -n %{devname}
%{_bindir}/directfb-config
%{_includedir}/directfb
%{_includedir}/directfb-internal
%{_includedir}/divine
%{_includedir}/fusiondale
%{_includedir}/fusionsound
%{_includedir}/fusionsound-internal
%{_includedir}/sawman
%{_includedir}/++dfb
%doc %{_mandir}/man1/directfb-csource.1*
%doc %{_mandir}/man1/dfbg.1*
%doc %{_mandir}/man5/directfbrc.5*
%{_libdir}/pkgconfig/*
%{_libdir}/lib*.so

%files -n %{libdirectfb}
%{_libdir}/libdirectfb-%{api}.so.%{major}*

%files -n %{libdirect}
%{_libdir}/libdirect-%{api}.so.%{major}*

%files -n %{libppdfb}
%{_libdir}/lib++dfb-%{api}.so.%{major}*

%files -n %{libfusion}
%{_libdir}/libfusion-%{api}.so.%{major}*

%files -n %{libfusiondale}
%{_libdir}/libfusiondale-%{api}.so.%{major}*

%files -n %{libfusionsound}
%{_libdir}/libfusionsound-%{api}.so.%{major}*

%files -n %{libuniquewm}
%{_libdir}/libuniquewm-%{api}.so.%{major}*

%files -n %{libdivine}
%{_libdir}/libdivine-%{api}.so.%{major}*

%files -n %{libsawman}
%{_libdir}/libsawman-%{api}.so.%{major}*

%ifarch %{arm}
%files -n %{libdavinci}
%{_libdir}/libdavinci_c64x.so.0
%{_libdir}/libdavinci_c64x.so.0.0.0
%endif

%files doc
%doc docs/html/*.html
%doc README* AUTHORS NEWS TODO
