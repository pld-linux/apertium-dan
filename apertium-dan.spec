Summary:	Danish language module for Apertium
Summary(pl.UTF-8):	Moduł języka duńskiego dla Apertium
Name:		apertium-dan
Version:	0.7.1
Release:	1
License:	GPL v2+
Group:		Applications/Text
Source0:	https://github.com/apertium/%{name}/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	636fce96dce5155ce3f86c022ed97bf8
URL:		https://www.apertium.org/
BuildRequires:	apertium-devel >= 3.6.0
BuildRequires:	autoconf >= 2.52
BuildRequires:	automake
BuildRequires:	lttoolbox-devel >= 3.5.0
BuildRequires:	pkgconfig
BuildRequires:	vislcg3-devel >= 1.3.0
Requires:	apertium >= 3.6.0
Requires:	lttoolbox >= 3.5.0
Requires:	vislcg3 >= 1.3.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%undefine	_debugsource_packages

%description
Apertium monolingual language module for Danish. Provides
morphological analysis and generation for use by Apertium language
pairs.

%description -l pl.UTF-8
Moduł jednojęzyczny Apertium dla języka duńskiego. Zapewnia analizę i
generację morfologiczną do użytku przez pary językowe Apertium.

%prep
%setup -q

%build
%{__aclocal}
%{__autoconf}
%{__automake}
%configure

%{__make}

%install
rm -rf $RPM_BUILD_ROOT
%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS README
%{_datadir}/apertium/%{name}
%{_datadir}/pkgconfig/%{name}.pc
