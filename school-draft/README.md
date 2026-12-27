# School page: unpublished draft (Dec 26, 2026)

Not live. Do not merge into main without Anton's go-ahead.

- index.html: the school page (4 languages), planned URL /school/
- main.html: main page with the "more about the school" link added
- brochure.html, programma.pdf: program brochure (RU, 2 pages)
- build.py, themes.py: build from this folder with `python3 build.py` (reads ../index.html, the live main page)

To publish: school/index.html and school/programma.pdf from this folder, plus main.html as the root index.html
(rebuild first if main has changed, so newer edits are not overwritten).

Language addresses (Dec 27): build.py also writes lang/{en,uk,ru,es}/index.html and lang/sitemap.xml from main.html.
When publishing, also upload those to /en/ /uk/ /ru/ /es/ and /sitemap.xml, so they get the school link too.
