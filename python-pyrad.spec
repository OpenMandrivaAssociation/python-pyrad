Name:		python-pyrad
Version:	2.5.4
Release:	1
Summary:	RADIUS tools
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/pyradius/pyrad
Source0:	pyrad-2.5.4.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
RADIUS tools.

%prep
%setup -q -n pyrad-2.5.4

%install -a
rm -rf %{buildroot}%{python_sitelib}/docs \
	%{buildroot}%{python_sitelib}/example

%files
%license LICENSE.txt
%doc CHANGES.rst README.rst
%{python_sitelib}/pyrad
%{python_sitelib}/pyrad-2.5.4.dist-info
