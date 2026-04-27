Name:           perl-HTML-Parser
Version:        3.83
Release:        1%{?dist}

Summary:        Perl modules for parsing and extracting information from HTML documents
Summary(ru):    Perl-модули для разбора HTML и извлечения информации из HTML-документов

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/pod/HTML::Parser
Source0:        https://www.cpan.org/authors/id/O/OA/OALDERS/HTML-Parser-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(HTML::Tagset) >= 3.24
BuildRequires:  perl(HTTP::Message) >= 6.46

Requires:       perl
Requires:       perl(HTML::Tagset) >= 3.24
Requires:       perl(HTTP::Message) >= 6.46

%description
HTML::Parser is a set of Perl modules for parsing HTML documents and extracting
information from HTML text. It can be used to analyze markup, process document
structure, and build higher-level tools for HTML content handling.

%description -l ru
HTML::Parser — набор Perl-модулей для разбора HTML-документов и извлечения
информации из HTML-текста. Позволяет анализировать разметку, обрабатывать
структуру документа и служит основой для инструментов работы с HTML-контентом.

%prep
%autosetup -n HTML-Parser-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 3.83-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
