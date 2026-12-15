# Report

`main.tex` (IEEEtran, conference) puts together the sections first written in the three
package repositories. To build the PDF:

```sh
latexmk -pdf main.tex        # or: tectonic -X compile main.tex
```

Since 16 December the sections are edited here: the campus set was removed from them.
Do not run `sync_sections.sh` again, it would bring the old versions back.
`abstract.tex` and `acknowledgement.tex` live only here.
