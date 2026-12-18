%global mingw_build_ucrt64 1
%global mingw_build_ucrtarm64 1
# win32/win64 build with the clang supplement drivers: the qemu-ga MSI ships
# this DLL from clang/compiler-rt toolchain sysroots, where the GNU runtime
# DLLs do not exist, so nothing shipped here may import them.
%global mingw_toolchain_win32 clang
%global mingw_toolchain_win64 clang
%{?mingw_package_header}

# Run the testsuite
%global enable_tests 0

Name:           mingw-winpthreads
Version:        14.0.0
Release:        3.2%{?dist}
Summary:        MinGW pthread library

# The main license of winpthreads is MIT, but parts of this library
# are derived from the "Posix Threads library for Microsoft Windows"
# http://locklessinc.com/articles/pthreads_on_windows/
License:        BSD-3-Clause AND MIT AND LicenseRef-Fedora-Public-Domain
URL:            http://mingw-w64.sourceforge.net/
Source0:        http://downloads.sourceforge.net/mingw-w64/mingw-w64-v%{version}%{?pre:-%{pre}}.tar.bz2
# Clear TLS slot to avoid recycled _pthread_v
# https://sourceforge.net/p/mingw-w64/mingw-w64/ci/c4ec7b6e63fcdcb9d5d9aebd7bf513c28b055cdf/
Patch0:         clear_tls.patch

BuildArch:      noarch

BuildRequires:  make
# The win32/win64 clang columns dispatch to the supplement drivers only from
# 152-1.9 on; older macros would silently build against libgcc.  The headers
# must be named: mingw32-gcc-c++ used to pull them in.
BuildRequires:  mingw32-filesystem >= 152-1.9
BuildRequires:  mingw32-clang
BuildRequires:  mingw32-binutils
BuildRequires:  mingw32-headers
BuildRequires:  mingw32-crt
BuildRequires:  mingw32-compiler-rt >= 22.1.8

BuildRequires:  mingw64-filesystem >= 152-1.9
BuildRequires:  mingw64-clang
BuildRequires:  mingw64-binutils
BuildRequires:  mingw64-headers
BuildRequires:  mingw64-crt
BuildRequires:  mingw64-compiler-rt >= 22.1.8
# llvm-windres, standing in for GNU windres on the clang columns (GNU windres
# preprocesses by invoking <triplet>-gcc, which is not installed).
BuildRequires:  llvm

BuildRequires:  ucrt64-filesystem >= 133
BuildRequires:  ucrt64-gcc-c++
BuildRequires:  ucrt64-crt

# There is no gcc-c++ for the Windows on ARM64 target: GNU binutils has no
# usable AArch64 PE/COFF support, so the toolchain is clang, lld and the llvm-*
# tools, reached through the aarch64-w64-mingw32-* drivers in ucrtarm64-clang.
# The headers and the CRT therefore have to be asked for explicitly, as the
# other targets get them through mingwXX-gcc-c++.
BuildRequires:  ucrtarm64-filesystem >= 152
BuildRequires:  ucrtarm64-clang
BuildRequires:  ucrtarm64-headers
BuildRequires:  ucrtarm64-crt
# The drivers always link -rtlib=compiler-rt, so the builtins have to be
# present even for a pure C DLL (__chkstk comes from there on AArch64).
BuildRequires:  ucrtarm64-compiler-rt >= 22.1.8

%if 0%{?enable_tests}
BuildRequires:  wine-wow
%endif


%description
The POSIX 1003.1-2001 standard defines an application programming
interface (API) for writing multithreaded applications. This interface
is known more commonly as pthreads. A good number of modern operating
systems include a threading library of some kind: Solaris (UI)
threads, Win32 threads, DCE threads, DECthreads, or any of the draft
revisions of the pthreads standard. The trend is that most of these
systems are slowly adopting the pthreads standard API, with
application developers following suit to reduce porting woes.

Win32 does not, and is unlikely to ever, support pthreads
natively. This project seeks to provide a freely available and
high-quality solution to this problem.


# Win32
%package -n mingw32-winpthreads
Summary:        MinGW pthread library for the win32 target

%description -n mingw32-winpthreads
The POSIX 1003.1-2001 standard defines an application programming
interface (API) for writing multithreaded applications. This interface
is known more commonly as pthreads. A good number of modern operating
systems include a threading library of some kind: Solaris (UI)
threads, Win32 threads, DCE threads, DECthreads, or any of the draft
revisions of the pthreads standard. The trend is that most of these
systems are slowly adopting the pthreads standard API, with
application developers following suit to reduce porting woes.

Win32 does not, and is unlikely to ever, support pthreads
natively. This project seeks to provide a freely available and
high-quality solution to this problem.


%package -n mingw32-winpthreads-static
Summary:        Static version of the MinGW Windows pthreads library
Requires:       mingw32-winpthreads = %{version}-%{release}

%description -n mingw32-winpthreads-static
Static version of the MinGW Windows pthreads library.


# Win64
%package -n mingw64-winpthreads
Summary:        MinGW pthread library for the win64 target
Obsoletes:      mingw64-pthreads < 2.8.0-25.20110511cvs

%description -n mingw64-winpthreads
The POSIX 1003.1-2001 standard defines an application programming
interface (API) for writing multithreaded applications. This interface
is known more commonly as pthreads. A good number of modern operating
systems include a threading library of some kind: Solaris (UI)
threads, Win32 threads, DCE threads, DECthreads, or any of the draft
revisions of the pthreads standard. The trend is that most of these
systems are slowly adopting the pthreads standard API, with
application developers following suit to reduce porting woes.

Win32 does not, and is unlikely to ever, support pthreads
natively. This project seeks to provide a freely available and
high-quality solution to this problem.


%package -n mingw64-winpthreads-static
Summary:        Static version of the MinGW Windows pthreads library
Requires:       mingw64-winpthreads = %{version}-%{release}

%description -n mingw64-winpthreads-static
Static version of the MinGW Windows pthreads library.


%package -n ucrt64-winpthreads
Summary:        MinGW pthread library for the win64 target

%description -n ucrt64-winpthreads
The POSIX 1003.1-2001 standard defines an application programming
interface (API) for writing multithreaded applications. This interface
is known more commonly as pthreads. A good number of modern operating
systems include a threading library of some kind: Solaris (UI)
threads, Win32 threads, DCE threads, DECthreads, or any of the draft
revisions of the pthreads standard. The trend is that most of these
systems are slowly adopting the pthreads standard API, with
application developers following suit to reduce porting woes.

Win32 does not, and is unlikely to ever, support pthreads
natively. This project seeks to provide a freely available and
high-quality solution to this problem.


%package -n ucrt64-winpthreads-static
Summary:        Static version of the MinGW Windows pthreads library
Requires:       ucrt64-winpthreads = %{version}-%{release}

%description -n ucrt64-winpthreads-static
Static version of the MinGW Windows pthreads library.


# Windows on ARM64
%package -n ucrtarm64-winpthreads
Summary:        MinGW pthread library for the Windows on ARM64 target

%description -n ucrtarm64-winpthreads
The POSIX 1003.1-2001 standard defines an application programming
interface (API) for writing multithreaded applications. This interface
is known more commonly as pthreads. A good number of modern operating
systems include a threading library of some kind: Solaris (UI)
threads, Win32 threads, DCE threads, DECthreads, or any of the draft
revisions of the pthreads standard. The trend is that most of these
systems are slowly adopting the pthreads standard API, with
application developers following suit to reduce porting woes.

Win32 does not, and is unlikely to ever, support pthreads
natively. This project seeks to provide a freely available and
high-quality solution to this problem.


%package -n ucrtarm64-winpthreads-static
Summary:        Static version of the MinGW Windows pthreads library
Requires:       ucrtarm64-winpthreads = %{version}-%{release}

%description -n ucrtarm64-winpthreads-static
Static version of the MinGW Windows pthreads library.

%{?mingw_debug_package}


%prep
%autosetup -p1 -n mingw-w64-v%{version}%{?pre:-%{pre}}


%build
# GNU windres preprocesses .rc files by invoking <triplet>-gcc, which is not
# installed for the clang-driven win32/win64 columns.  llvm-windres is a
# drop-in windres that preprocesses with clang instead; it needs the target
# spelled out, and configure's RC must be one word, so wrap it per target.
for t in i686-w64-mingw32 x86_64-w64-mingw32 ; do
    printf '#!/bin/sh\nexec llvm-windres --target=%%s "$@"\n' $t \
        > %{_builddir}/$t-windres-clang
    chmod +x %{_builddir}/$t-windres-clang
done

pushd mingw-w64-libraries/winpthreads
    # Filter out -fstack-protector and -lssp from LDFLAGS as libssp is not yet potentially built with the bootstrap gcc
    UCRT64_LDFLAGS="`echo %{ucrt64_ldflags} | sed 's|-fstack-protector||' | sed 's|-lssp||'`"
    MINGW32_CONFIGURE_ARGS="RC=%{_builddir}/i686-w64-mingw32-windres-clang"
    MINGW64_CONFIGURE_ARGS="RC=%{_builddir}/x86_64-w64-mingw32-windres-clang"
    # --unwindlib=none: the clang drivers' -unwindlib=libunwind precedes "$@"
    # and the last occurrence wins; winpthreads is pure C, needs no unwinder,
    # and must not wait for (or import) libunwind.  Two dashes: libtool only
    # forwards the --unwindlib=* spelling to the link.  The win32/win64
    # macro ldflags are empty under the clang columns, so the override is the
    # whole value there.
    MINGW32_LDFLAGS="--unwindlib=none"
    MINGW64_LDFLAGS="--unwindlib=none"
    UCRTARM64_LDFLAGS="%{ucrtarm64_ldflags} --unwindlib=none"
    %mingw_configure
    %mingw_make_build
popd


%install
pushd mingw-w64-libraries/winpthreads
    %mingw_make_install
popd
# Drop all .la files
find %{buildroot} -name "*.la" -delete


%check
%if 0%{?enable_tests}
# Prepare a wine prefix
export WINEPREFIX=/tmp/wine-winpthreads
mkdir $WINEPREFIX
winecfg || :

# Run the tests
pushd mingw-w64-libraries/winpthreads
    %mingw_make check -k || :
popd

# Clean up the wine prefix
wineserver --kill || :
rm -rf /tmp/wine-winpthreads
%endif

%if 0%{?mingw_build_ucrtarm64} == 1
# Verify the ucrtarm64 result rather than trust it: the first DLL linked with
# the clang/lld toolchain.  Only llvm-* tools below; GNU nm/ar/objdump
# silently mis-read aarch64 PE/COFF.  %%check runs after the BRP passes.

# 1. The DLL really is a Windows ARM64 PE.
%{ucrtarm64_objdump} -f %{buildroot}%{ucrtarm64_bindir}/libwinpthread-1.dll
%{ucrtarm64_objdump} -f %{buildroot}%{ucrtarm64_bindir}/libwinpthread-1.dll \
    | grep -q 'file format coff-arm64'

# 2. Every shipped archive still carries its ar symbol index.
for a in %{buildroot}%{ucrtarm64_libdir}/libwinpthread.a \
         %{buildroot}%{ucrtarm64_libdir}/libpthread.a \
         %{buildroot}%{ucrtarm64_libdir}/libwinpthread.dll.a \
         %{buildroot}%{ucrtarm64_libdir}/libpthread.dll.a ; do
    magic=$(od -A n -t x1 -N 10 "$a" | tr -d ' \n')
    echo "archive $a: header $magic"
    test "$magic" = "213c617263683e0a2f20"
    %{ucrtarm64_nm} --print-armap "$a" | grep "pthread_create in "
done

# 3. Link test: a pthread consumer has to compile and link against what is
#    about to be packaged, both against the import library and statically.
#    The executables cannot be run here (x86_64 host, ARM64 PE), so only the
#    link and the resulting file format are checked.  -unwindlib=none for the
#    same reason as in %%build.
armcheck=%{_builddir}/ucrtarm64-winpthreads-check
rm -rf $armcheck
mkdir -p $armcheck
cat > $armcheck/t.c <<'EOF'
#include <pthread.h>
#include <stdio.h>

static void *worker (void *arg)
{
  return arg;
}

int main (void)
{
  pthread_t th;
  void *ret = NULL;

  if (pthread_create (&th, NULL, worker, (void *) 0x2a) != 0)
    return 1;
  if (pthread_join (th, &ret) != 0)
    return 1;
  printf ("%%p\n", ret);
  return ret == (void *) 0x2a ? 0 : 1;
}
EOF

# Shared: -lpthread resolves to libpthread.dll.a -> libwinpthread-1.dll.
%{ucrtarm64_cc} -unwindlib=none -I%{buildroot}%{ucrtarm64_includedir} $armcheck/t.c \
    -L%{buildroot}%{ucrtarm64_libdir} -lpthread -o $armcheck/t.exe
%{ucrtarm64_objdump} -f $armcheck/t.exe
%{ucrtarm64_objdump} -f $armcheck/t.exe | grep -q 'file format coff-arm64'
%{ucrtarm64_objdump} -p $armcheck/t.exe | grep -i 'libwinpthread-1.dll'

# Static: the same program against ucrtarm64-winpthreads-static, which must
# not end up importing the DLL.  Capture the imports first: under "!" a
# crashed objdump would count as "pattern absent" and pass.
%{ucrtarm64_cc} -unwindlib=none -I%{buildroot}%{ucrtarm64_includedir} $armcheck/t.c \
    -L%{buildroot}%{ucrtarm64_libdir} -Wl,-Bstatic -lpthread -Wl,-Bdynamic \
    -o $armcheck/t-static.exe
%{ucrtarm64_objdump} -f $armcheck/t-static.exe
%{ucrtarm64_objdump} -f $armcheck/t-static.exe | grep -q 'file format coff-arm64'
imports=$(%{ucrtarm64_objdump} -p $armcheck/t-static.exe)
if echo "$imports" | grep -qi 'libwinpthread-1.dll'; then
    echo "ERROR: the static link imports libwinpthread-1.dll" >&2
    exit 1
fi

rm -rf "$armcheck"
%endif

# The win32/win64 DLLs are now linked with the clang supplement drivers, and
# the qemu-ga MSI ships them from sysroots where the GNU runtime DLLs do not
# exist: nothing here may import libgcc, libssp or libunwind.  A pthread
# consumer must still link through the same drivers.
wincheck=%{_builddir}/win-winpthreads-check
rm -rf $wincheck
mkdir -p $wincheck
cat > $wincheck/t.c <<'EOF'
#include <pthread.h>
#include <stdio.h>

static void *worker (void *arg)
{
  return arg;
}

int main (void)
{
  pthread_t th;
  void *ret = NULL;

  if (pthread_create (&th, NULL, worker, (void *) 0x2a) != 0)
    return 1;
  if (pthread_join (th, &ret) != 0)
    return 1;
  printf ("%%p\n", ret);
  return ret == (void *) 0x2a ? 0 : 1;
}
EOF

for t in i686-w64-mingw32 x86_64-w64-mingw32 ; do
  case $t in
    i686-*)
      wlibdir=%{buildroot}%{mingw32_libdir}
      wbindir=%{buildroot}%{mingw32_bindir}
      wincdir=%{buildroot}%{mingw32_includedir}
      peformat=pei-i386
      ;;
    x86_64-*)
      wlibdir=%{buildroot}%{mingw64_libdir}
      wbindir=%{buildroot}%{mingw64_bindir}
      wincdir=%{buildroot}%{mingw64_includedir}
      peformat=pei-x86-64
      ;;
  esac

  # 1. The DLL is the right PE and imports no GNU runtime or unwinder DLL.
  #    Capture first: under "if" a crashed objdump counts as pattern-absent.
  $t-objdump -f $wbindir/libwinpthread-1.dll | grep -q "file format $peformat"
  imports=$($t-objdump -p $wbindir/libwinpthread-1.dll | grep 'DLL Name' || :)
  echo "$t libwinpthread-1.dll imports: $imports"
  if echo "$imports" | grep -qiE 'libgcc|libssp|libunwind'; then
    echo "ERROR: $t libwinpthread-1.dll imports a GNU runtime or unwinder DLL" >&2
    exit 1
  fi

  # 2. A pthread consumer links through the clang drivers, shared and static.
  $t-clang --unwindlib=none -I$wincdir $wincheck/t.c \
      -L$wlibdir -lpthread -o $wincheck/t-$t.exe
  $t-objdump -f $wincheck/t-$t.exe | grep -q "file format $peformat"
  $t-objdump -p $wincheck/t-$t.exe | grep -i 'libwinpthread-1.dll'

  $t-clang --unwindlib=none -I$wincdir $wincheck/t.c \
      -L$wlibdir -Wl,-Bstatic -lpthread -Wl,-Bdynamic -o $wincheck/t-static-$t.exe
  imports=$($t-objdump -p $wincheck/t-static-$t.exe)
  if echo "$imports" | grep -qi 'libwinpthread-1.dll'; then
    echo "ERROR: the $t static link imports libwinpthread-1.dll" >&2
    exit 1
  fi
done
rm -rf "$wincheck"


# Win32
%files -n mingw32-winpthreads
%license COPYING
%{mingw32_bindir}/libwinpthread-1.dll
%{mingw32_libdir}/libwinpthread.dll.a
%{mingw32_libdir}/libpthread.dll.a
%{mingw32_includedir}/pthread.h
%{mingw32_includedir}/pthread_compat.h
%{mingw32_includedir}/pthread_signal.h
%{mingw32_includedir}/pthread_time.h
%{mingw32_includedir}/pthread_unistd.h
%{mingw32_includedir}/sched.h
%{mingw32_includedir}/semaphore.h

%files -n mingw32-winpthreads-static
%{mingw32_libdir}/libwinpthread.a
%{mingw32_libdir}/libpthread.a

# Win64
%files -n mingw64-winpthreads
%license COPYING
%{mingw64_bindir}/libwinpthread-1.dll
%{mingw64_libdir}/libwinpthread.dll.a
%{mingw64_libdir}/libpthread.dll.a
%{mingw64_includedir}/pthread.h
%{mingw64_includedir}/pthread_compat.h
%{mingw64_includedir}/pthread_signal.h
%{mingw64_includedir}/pthread_time.h
%{mingw64_includedir}/pthread_unistd.h
%{mingw64_includedir}/sched.h
%{mingw64_includedir}/semaphore.h

%files -n mingw64-winpthreads-static
%{mingw64_libdir}/libwinpthread.a
%{mingw64_libdir}/libpthread.a

# ucrt64
%files -n ucrt64-winpthreads
%license COPYING
%{ucrt64_bindir}/libwinpthread-1.dll
%{ucrt64_libdir}/libwinpthread.dll.a
%{ucrt64_libdir}/libpthread.dll.a
%{ucrt64_includedir}/pthread.h
%{ucrt64_includedir}/pthread_compat.h
%{ucrt64_includedir}/pthread_signal.h
%{ucrt64_includedir}/pthread_time.h
%{ucrt64_includedir}/pthread_unistd.h
%{ucrt64_includedir}/sched.h
%{ucrt64_includedir}/semaphore.h

%files -n ucrt64-winpthreads-static
%{ucrt64_libdir}/libwinpthread.a
%{ucrt64_libdir}/libpthread.a

# Windows on ARM64
%files -n ucrtarm64-winpthreads
%license COPYING
%{ucrtarm64_bindir}/libwinpthread-1.dll
%{ucrtarm64_libdir}/libwinpthread.dll.a
%{ucrtarm64_libdir}/libpthread.dll.a
%{ucrtarm64_includedir}/pthread.h
%{ucrtarm64_includedir}/pthread_compat.h
%{ucrtarm64_includedir}/pthread_signal.h
%{ucrtarm64_includedir}/pthread_time.h
%{ucrtarm64_includedir}/pthread_unistd.h
%{ucrtarm64_includedir}/sched.h
%{ucrtarm64_includedir}/semaphore.h

%files -n ucrtarm64-winpthreads-static
%{ucrtarm64_libdir}/libwinpthread.a
%{ucrtarm64_libdir}/libpthread.a


%changelog
* Fri Dec 18 2026 Erik Berg <fedora@slipsprogrammor.no> - 14.0.0-3.2
- Build the win32 and win64 targets with the clang supplement drivers:
  the qemu-ga MSI ships libwinpthread-1.dll from clang/compiler-rt
  toolchain sysroots, where the GNU runtime DLLs do not exist
- New checks assert the x86 DLLs import no libgcc, libssp or libunwind,
  and link a pthread consumer through the same drivers

* Fri Dec 18 2026 Erik Berg <fedora@slipsprogrammor.no> - 14.0.0-3.1
- Add winpthreads for the Windows on ARM64 target

* Tue Oct 20 2026 Sandro Mani <manisandro@gmail.com> - 14.0.0-3
- Add clear_tls.patch

* Thu Jul 16 2026 Fedora Release Engineering <releng@fedoraproject.org> - 14.0.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_45_Mass_Rebuild

* Wed Apr 15 2026 Sandro Mani <manisandro@gmail.com> - 14.0.0-1
- Update to 14.0.0

* Fri Jan 16 2026 Fedora Release Engineering <releng@fedoraproject.org> - 13.0.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_44_Mass_Rebuild

* Thu Jul 24 2025 Fedora Release Engineering <releng@fedoraproject.org> - 13.0.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_43_Mass_Rebuild

* Thu Jul 17 2025 Sandro Mani <manisandro@gmail.com> - 13.0.0-1
- Update to 13.0.0

* Fri Jan 17 2025 Fedora Release Engineering <releng@fedoraproject.org> - 12.0.0-4
- Rebuilt for https://fedoraproject.org/wiki/Fedora_42_Mass_Rebuild

* Mon Oct 14 2024 Sandro Mani <manisandro@gmail.com> - 12.0.0-3
- Rebuild for fixed mingw-crt

* Thu Jul 18 2024 Fedora Release Engineering <releng@fedoraproject.org> - 12.0.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_41_Mass_Rebuild

* Tue Jul 16 2024 Sandro Mani <manisandro@gmail.com> - 12.0.0-1
- Update to 12.0.0

* Thu Jan 25 2024 Fedora Release Engineering <releng@fedoraproject.org> - 11.0.1-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_40_Mass_Rebuild

* Sun Jan 21 2024 Fedora Release Engineering <releng@fedoraproject.org> - 11.0.1-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_40_Mass_Rebuild

* Thu Aug 17 2023 Sandro Mani <manisandro@gmail.com> - 11.0.1-1
- Update to 11.0.1

* Thu Jul 20 2023 Fedora Release Engineering <releng@fedoraproject.org> - 11.0.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_39_Mass_Rebuild

* Sun Apr 30 2023 Sandro Mani <manisandro@gmail.com> - 11.0.0-1
- Update to 11.0.0

* Thu Jan 19 2023 Fedora Release Engineering <releng@fedoraproject.org> - 10.0.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_38_Mass_Rebuild

* Wed May 04 2022 Sandro Mani <manisandro@gmail.com> - 10.0.0-2
- Rebuild for standard dll provides move to mingw-crt
- Spec cleanups

* Tue Apr 26 2022 Sandro Mani <manisandro@gmail.com> - 10.0.0-1
- Update to 10.0.0

* Fri Mar 25 2022 Sandro Mani <manisandro@gmail.com> - 9.0.0-7
- Rebuild with mingw-gcc-12

* Fri Mar 25 2022 Sandro Mani <manisandro@gmail.com> - 9.0.0-6
- Rebuild with gcc-12

* Wed Feb 23 2022 Marc-André Lureau <marcandre.lureau@redhat.com> - 9.0.0-5
- Add ucrt64 target (bootstrap=0)

* Wed Feb 23 2022 Marc-André Lureau <marcandre.lureau@redhat.com> - 9.0.0-4
- Add ucrt64 target (bootstrap=1)

* Thu Jan 20 2022 Fedora Release Engineering <releng@fedoraproject.org> - 9.0.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_36_Mass_Rebuild

* Thu Jul 22 2021 Fedora Release Engineering <releng@fedoraproject.org> - 9.0.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_35_Mass_Rebuild

* Fri Jul 09 2021 Sandro Mani <manisandro@gmail.com> - 9.0.0-1
- Update to 9.0.0

* Mon May 17 2021 Sandro Mani <manisandro@gmail.com> - 8.0.2-1
- Update to 8.0.2

* Tue Jan 26 2021 Fedora Release Engineering <releng@fedoraproject.org> - 8.0.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_34_Mass_Rebuild

* Tue Jan 19 2021 Sandro Mani <manisandro@gmail.com> - 8.0.0-1
- Update to 8.0.0

* Tue Jul 28 2020 Fedora Release Engineering <releng@fedoraproject.org> - 7.0.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_33_Mass_Rebuild

* Sat Jun 20 2020 Sandro Mani <manisandro@gmail.com> - 7.0.0-1
- Update to 7.0.0

* Wed Jan 29 2020 Fedora Release Engineering <releng@fedoraproject.org> - 6.0.0-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_32_Mass_Rebuild

* Thu Jul 25 2019 Fedora Release Engineering <releng@fedoraproject.org> - 6.0.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_31_Mass_Rebuild

* Tue May 07 2019 Sandro Mani <manisandro@gmail.com> - 6.0.0-1
- Update to 6.0.0

* Fri Feb 01 2019 Fedora Release Engineering <releng@fedoraproject.org> - 5.0.4-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_30_Mass_Rebuild

* Fri Jul 13 2018 Fedora Release Engineering <releng@fedoraproject.org> - 5.0.4-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_29_Mass_Rebuild

* Mon Jul 09 2018 Kalev Lember <klember@redhat.com> - 5.0.4-1
- Update to 5.0.4

* Thu Jun 14 2018 Sandro Mani <manisandro@gmail.com> - 5.0.3-1
- Update to 5.0.3

* Thu Feb 08 2018 Fedora Release Engineering <releng@fedoraproject.org> - 5.0.2-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_28_Mass_Rebuild

* Wed Jul 26 2017 Fedora Release Engineering <releng@fedoraproject.org> - 5.0.2-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Mass_Rebuild

* Wed May 17 2017 Kalev Lember <klember@redhat.com> - 5.0.2-1
- Update to 5.0.2

* Fri Feb 10 2017 Fedora Release Engineering <releng@fedoraproject.org> - 5.0.1-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_26_Mass_Rebuild

* Thu Jan 26 2017 Kalev Lember <klember@redhat.com> - 5.0.1-1
- Update to 5.0.1

* Wed Oct 26 2016 Kalev Lember <klember@redhat.com> - 5.0.0-1
- Update to 5.0.0
- Don't set group tags
- Use license macro

* Sun Mar 27 2016 Erik van Pienbroek <epienbro@fedoraproject.org> - 5.0-0.1.rc2
- Update to 5.0-rc2

* Thu Feb  4 2016 Erik van Pienbroek <epienbro@fedoraproject.org> - 4.9.999-0.3.trunk.git38410a.20160204
- Update to 20160204 snapshot (git rev 38410a)

* Thu Feb 04 2016 Fedora Release Engineering <releng@fedoraproject.org> - 4.9.999-0.2.trunk.git5e2e73.20151224
- Rebuilt for https://fedoraproject.org/wiki/Fedora_24_Mass_Rebuild

* Thu Dec 24 2015 Erik van Pienbroek <epienbro@fedoraproject.org> - 4.9.999-0.1.trunk.git.5e2e73.20151224
- Update to 20151224 snapshot (git rev 5e2e73)

* Wed Aug  5 2015 Erik van Pienbroek <epienbro@fedoraproject.org> - 4.0.4-1
- Update to 4.0.4

* Wed Jun 17 2015 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 4.0.2-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_23_Mass_Rebuild

* Fri Apr 24 2015 Erik van Pienbroek <epienbro@fedoraproject.org> - 4.0.2-1
- Update to 4.0.2

* Sun Mar 29 2015 Erik van Pienbroek <epienbro@fedoraproject.org> - 4.0.1-1
- Update to 4.0.1

* Sat Mar 21 2015 Erik van Pienbroek <epienbro@fedoraproject.org> - 4.0.0-1
- Update to 4.0.0

* Sat Mar  7 2015 Erik van Pienbroek <epienbro@fedoraproject.org> - 4.0-0.2.rc3
- Update to 4.0rc3

* Mon Jan 26 2015 Erik van Pienbroek <epienbro@fedoraproject.org> - 4.0-0.1.rc1
- Update to 4.0rc1

* Mon Dec 22 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.9.999-0.5.trunk.git.f7337b.20141222
- Update to 20141222 snapshot (git rev f7337b)

* Tue Dec  9 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.9.999-0.4.trunk.git.dadc8f.20141209
- Update to 20141209 snapshot (git rev dadc8f)

* Wed Dec  3 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.9.999-0.2.trunk.git.a5c151.20141203
- Update to 20141203 snapshot (git rev a5c151)

* Fri Sep 12 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.9.999-0.1.trunk.git.b08afb.20140912
- Update to 20140912 snapshot (git rev b08afb)
- Bump version as upstream released mingw-w64 v3.2.0 recently (which is not based on the trunk branch)

* Wed Jul 30 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.1.999-0.7.trunk.gitec1ff7.20140730
- Update to 20140730 snapshot (git rev ec1ff7)

* Sat Jun 07 2014 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 3.1.999-0.6.trunk.git502c72.20140524
- Rebuilt for https://fedoraproject.org/wiki/Fedora_21_Mass_Rebuild

* Wed May 28 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.1.999-0.5.trunk.git502c72.20140524
- Update to 20140524 snapshot (git rev 502c72)
- Upstream has switched from SVN to Git

* Mon Apr  7 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.1.999-0.4.trunk.r6560.20140407
- Update to r6560 (20140407 snapshot)
- Fixes potential deadlock

* Mon Feb 24 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.1.999-0.3.trunk.r6497.20140224
- Update to r6497 (20140224 snapshot)

* Fri Jan 24 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.1.999-0.2.trunk.r6460.20140124
- Update to r6460 (20140124 snapshot)

* Thu Jan  9 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.1.999-0.1.trunk.r6432.20140104
- Bump version to keep working upgrade path

* Mon Jan  6 2014 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.0.999-0.2.trunk.r6432.20140104
- Update to r6432 (20140104 snapshot)

* Wed Nov 20 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.0.999-0.1.trunk.r6379.20131120
- Update to r6379 (20131120 snapshot)

* Fri Sep 20 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 3.0.0-1
- Update to 3.0.0

* Sat Sep  7 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 2.0.999-0.7.trunk.r6233.20130907
- Update to r6233 (20130907)
- Fixes mingw-libvirt build failure

* Fri Aug 16 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 2.0.999-0.6.trunk.r6069.20130810
- Update to r6069 (20130810 snapshot)

* Fri Jun 28 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 2.0.999-0.5.trunk.r5915.20130628
- Update to r5915 (20130628 snapshot)

* Sat May 11 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 2.0.999-0.4.trunk.20130509
- Simplified the BuildRequires
- Added a clarification for the combined license
- Added conflicts for mingw{32,64}-headers versions which also provide pthread headers

* Thu May  9 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 2.0.999-0.3.trunk.20130509
- Added -static subpackages
- Changed license to MIT and BSD

* Thu May  9 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 2.0.999-0.2.trunk.20130509
- Update to 20130509 snapshot
- Make the testsuite optional

* Mon Apr 29 2013 Erik van Pienbroek <epienbro@fedoraproject.org> - 2.0.999-0.1.trunk.20130429
- Update to 20130429 snapshot

* Fri Feb 24 2012 Erik van Pienbroek <epienbro@fedoraproject.org> - 0-0.1.20120224
- Initial package

