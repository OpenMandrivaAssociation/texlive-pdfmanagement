%global tl_name pdfmanagement
%global tl_revision 79164

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.97c
Release:	%{tl_revision}.1
Summary:	LaTeX PDF management bundle
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/pdfmanagement
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pdfmanagement.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pdfmanagement.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/pdfmanagement.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package is used to load LaTeX's PDF management code. The PDF
management code offers backend independent interfaces to central PDF
dictionaries, tools to create annotations, outlines, form Xobjects, form
fields, to embed files, and to handle PDF standards. The code is
currently provided as independent package. It is automatically loaded if
a document uses \DocumentMetadata. It can also be loaded as a package.
At a later stage it will be integrated into the LaTeX kernel (or in
parts into permanent support packages).

