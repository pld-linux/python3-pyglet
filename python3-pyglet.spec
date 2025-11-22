#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_with	tests	# unit tests (display required)

%define		module	pyglet
Summary:	A cross-platform windowing and multimedia library for Python
Summary(pl.UTF-8):	Międzyplatformowa biblioteka Pythona do obsługi okien i multimediów
Name:		python3-%{module}
Version:	2.1.11
Release:	1
License:	BSD
Group:		Development/Languages/Python
#Source0Download: https://pypi.org/simple/pyglet/
Source0:	https://files.pythonhosted.org/packages/source/p/pyglet/%{module}-%{version}.tar.gz
# Source0-md5:	db554b43f5e017b294d0f13113931d3c
Patch0:		pyglet-sphinx_autodoc_typehints.patch
URL:		https://pyglet.org/
BuildRequires:	python3-devel >= 1:3.8
BuildRequires:	python3-setuptools
%if %{with tests}
BuildRequires:	OpenGL >= 3
BuildRequires:	python3-pytest
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%if %{with doc}
BuildRequires:	python3-sphinx_autodoc_typehints >= 2.0.1
BuildRequires:	python3-sphinx_rtd_theme >= 2.0.0
BuildRequires:	sphinx-pdg-3 >= 7.1.2
%endif
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
pyglet provides an object-oriented programming interface for
developing games and other visually-rich applications.

%description -l pl.UTF-8
pyglet dostarcza interfejs do programowania zorientowanego obiektowo
dla rozwoju gier i innych aplikacji wizualnych.

%package apidocs
Summary:	API documentation for Python pyglet module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona pyglet
Group:		Documentation

%description apidocs
API documentation for Python pyglet module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona pyglet.

%prep
%setup -q -n %{module}-%{version}
%patch -P0 -p1

%build
%py3_build

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
%{__python3} -m pytest tests
%endif

%if %{with doc}
PYTHONPATH=$(pwd) \
%{__make} -C doc html \
	SPHINXBUILD=sphinx-build-3
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md RELEASE_NOTES
%{py3_sitescriptdir}/pyglet
%{py3_sitescriptdir}/pyglet-%{version}-py*.egg-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc doc/_build/html/{_images,_static,internal,modules,programming_guide,*.html,*.js}
%endif
