# PSAU Graduation Project I
Section **6165**, project **4**, report cover date **2026/11**. Concise Chapters 2 and 3 edition **2026/12/01**.

Chapters 1–3 contain the introduction, background, and literature review. Section 4.2 of Chapter 4 introduces the proposed workflow, the early-alert path, and case revisions.

This is the complete XeLaTeX source. Start from `mainpage.tex`. The front matter, contents, lists, and chapters have separate TeX inputs. The package includes the institutional logo and five vector figures.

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
| chapters/chapter4.tex and chapters/chapter5.tex | Sections for design and conclusion. Chapter 4 includes the proposed workflow figure. |
| Figures/ | University logo and vector figures used in the report. |
| references.tex | Numbered sources cited in the report. Cite a source by its bibliography key. |
| appendix_sources.tex | Sources retained for technical options and later evaluation. |
| report-style.tex | Page, type, and layout settings. |
| mainpage.tex | Document order, references and appendices. |
