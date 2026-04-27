Name:           setools
Version:        4.6.0
Release:        1%{?dist}
Summary:        A set of tools for analyzing and managing SELinux security policies
Summary(ru):    Набор инструментов для анализа и управления политиками безопасности SELinux
License:        GPL-2.0-only AND LGPL-2.1-only
URL:            https://github.com/SELinuxProject/selinux/wiki

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        https://github.com/SELinuxProject/setools/releases/download/%{version}/%{name}-%{version}.tar.bz2

BuildRequires:  cython3
BuildRequires:  libselinux-devel
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       libselinux
Requires:       libsepol
Requires:       python3
Requires:       python3-networkx

%description
SETools is a collection of tools and Python modules designed to facilitate analysis and management
of SELinux security policies. It helps administrators and developers inspect, compare, and audit
policies and related data.

%description -l ru
SETools — набор утилит и Python-модулей для анализа и управления политиками безопасности SELinux.
Он помогает администраторам и разработчикам исследовать, сравнивать и проверять политики и связанные
с ними данные.

%prep
%autosetup -p1 -n %{name}
sed -i "s/, 'networkx>=2.0'//" setup.py

%build
python3 setup.py build_ext
%py3_build

%install
%py3_install
# RU: Не упаковываем русские man-страницы (как в исходном spec).
# EN: Do not package Russian man pages (as in the original spec).
rm -rf %{buildroot}%{_mandir}/ru

%files
%defattr(-,root,root,-)
%{_bindir}/apol
%{_bindir}/sechecker
%{_bindir}/sediff
%{_bindir}/sedta
%{_bindir}/seinfo
%{_bindir}/seinfoflow
%{_bindir}/sesearch
%{_mandir}/man1/*
%{python3_sitelib}/*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 4.6.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
