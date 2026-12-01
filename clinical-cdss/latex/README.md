# PSAU Graduation Project I
Section **6165**, project **4**, report cover date **2026/11**. Chapters 1–3 edition **2026/12/01**.

Chapters 1–3 contain the introduction, background, and literature review. Chapter 4 includes the approved workflow figure in section 4.2.1. The bibliography is in references.tex.

This is a complete native XeLaTeX source. Start from mainpage.tex. The cover files contain the editable title pages and bilingual institutional text. The logo is the sole artwork. The front matter, contents, lists, and chapters each have their own TeX inputs.

## Compile

Use XeLaTeX with the Times New Roman and Arial fonts installed. Book Antiqua is used if it is available. Otherwise, the preliminary titles use Noto Serif. Run the following from the extracted directory.

    xelatex -no-shell-escape -halt-on-error mainpage.tex
    xelatex -no-shell-escape -halt-on-error mainpage.tex

Run XeLaTeX again if the log requests a rerun. Rename the final mainpage.pdf to 6165Fyp1.pdf for distribution.

## Edit

| File | Contents |
| --- | --- |
| cover_page.tex and title_page.tex | Cover and inner title page. |
| front_matter.tex | Declaration, approval, acknowledgements, and both abstracts. |
| contents.tex | Linked outline and page references. |
| preliminary_lists.tex | Tables, figures, abbreviations, and keywords. |
| chapters/chapter1.tex | Introduction, project purpose, and overview. |
| chapters/chapter2.tex | Background concepts, examples, tables, and figures. |
| chapters/chapter3.tex | Literature review, comparison table, and design implications. |
| chapters/chapter4.tex and chapters/chapter5.tex | Report structure and the approved workflow figure in Chapter 4. |
| Figures/ | University logo and vector figures used in the report. |
| references.tex | Numbered sources cited in the report. Cite a source by its bibliography key. |
| report-style.tex | Page, type, and layout settings. |
| mainpage.tex | Document order, references and appendices. |
