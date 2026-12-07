# Report

`main.tex` (IEEEtran, conference) puts together the sections written in the three
package repositories. To refresh the sections, tables and figures and build the PDF:

```sh
./sync_sections.sh <folder that holds CS_423_Project_Gursel, _Cihangir and _Barlas>
latexmk -pdf main.tex        # or: tectonic -X compile main.tex
```

Edit the sections in their own repositories, not in `sections/`, since the next sync
overwrites them. `abstract.tex` and `acknowledgement.tex` live only here.
