# Discuss items: front matter

Recommendation first in each list. Every item can be answered in one line.

### OS [002] — copyright page, suggested citation

The current citation is "O. Steinbock and Claude Opus 5.5, *Physical Chemistry: A living, adaptable textbook*,
version 1.0 (…), DOI". Which citation should version 2 print?

1. **One citation, OS as the only author, with the model named in the citation itself** (recommended):
   "O. Steinbock, *Physical Chemistry: A living, adaptable textbook*, version 2.0, written with Claude Opus 5.5
   (Anthropic) (November 2026), https://doi.org/…". It keeps the credit visible. The title page, About the authors and the preface signature stay as they are,
   because they describe how the book was made. Zenodo then lists OS as the creator and names Claude in the
   description. A `CITATION.cff` with the same text gives GitHub's "Cite this repository" button.
2. **Keep the current two-name citation and add an alternative without Claude.** This is faithful to the title page,
   but two citations split the citation count and invite inconsistent references.
3. **Drop Claude from the citation without a note.** It is the simplest, but the citation then hides how the book was
   written, which the paper and the copyright page put in the foreground.

### OS [003] — copyright page, preface, Changing this book: publication details

The fields "[month year]", "[Zenodo DOI]" (three places), "[book's own web address]" (two places) and "[the MIT
License]" need values, and there is no LICENSE file in the repository. Which of the following does OS approve?

**a. Version and date.** "Version 2.0, November 2026" (or the actual release month) on the title page, in the
citation and in the preface, set once in a macro used by both editions. Git tag `v2.0`, GitHub Release with the PDF
(already planned in `work/v2/README.md`).
1. **Recommended:** as above, with one sentence in the preface's "A living textbook" saying that version 2 corrects
   and extends version 1 and that the reply letter in the repository lists every change.
2. Version 1.1, if OS sees the revision as minor. Not recommended, because v2 is the edition to advertise.

**b. DOI.** A PDF cannot contain its own DOI if the DOI is created only after the files are uploaded. The automatic
GitHub–Zenodo link archives a release only after it is published, so its DOI comes too late for the PDF.
1. **Recommended:** OS creates one Zenodo record by hand. Use "Reserve DOI" for version 2.0, print that DOI, then
   upload the PDF, the HTML zip and the source zip and publish. Zenodo also issues a concept DOI that always resolves
   to the newest version. Print both: "this version" and "all versions".
2. Print only the concept DOI. It is known after the first deposit and never changes, but it does not identify
   version 2.0 itself.
3. No DOI in v2. Not recommended: the citation then rests on a URL.

**c. Address of the HTML edition.** OS chose GitHub Pages behind a custom address (2026-11-14).
1. **Recommended:** if a domain is ready, print it. If not, print `https://osteinbock.github.io/PChemTextbook/`. The
   github.io address keeps working, and GitHub redirects it automatically once a custom domain is added later.
   Buying a domain is OS's own action.
2. Archive the HTML only on Zenodo, as a zip. It is durable but not browsable, so it is not recommended as the only
   copy.

**d. Repository visibility.** The book prints `https://github.com/osteinbock/PChemTextbook` and its issues page (copyright page,
Changing this book). The repository is private, so these links fail for readers. GitHub Pages from a private
repository also needs a paid plan.
1. **Recommended:** make the repository public at the v2 release, after a check that no file holds secrets or
   sealed planted errors (`pilot/sealed/` is already ignored).
2. Keep it private and remove the repository links from the book. Not recommended: the book's promise of open
   sources depends on them.

**e. Licenses.**
1. **Recommended:** keep CC BY 4.0 for text and figures and MIT for scripts and build files. Add `LICENSE` (MIT,
   © 2026 Oliver Steinbock) and `LICENSE-content.md` (CC BY 4.0 notice for text, figures and the data compilation),
   and replace "[the MIT License]" with a link to the file. Keep third-party notices beside their files:
   `tools/axe/LICENSE-axe-core.txt` already exists (MPL-2.0). The TeX Gyre fonts in `book/fonts/`, which the HTML
   edition serves, need their GUST Font License notice beside them. The cover font Inter (SIL OFL) needs its notice
   if its files are in the repository.
2. Use CC BY 4.0 for everything, code included. It is simpler, but CC itself advises against CC licenses for
   software.

### NEW-fm-1 — copyright page "How this book was written" and preface "How this book was made"

Both describe only version 1 ("reviewed in part by Oliver Steinbock"). Version 2 adds OS's reading of the whole book
and an outside AI review whose findings were triaged and answered. Should the statement say so?

1. **Recommended:** add one sentence to each. Copyright page: "Version 2 was revised in response to a review of the
   whole of version 1 by Oliver Steinbock and an independent review by [model name, OpenAI]; the reply letter in the
   repository answers every point." Change "reviewed in part" to match what OS did. OS supplies the reviewing
   model's exact name and confirms that his reading covered the whole book.
2. Only in the preface. The copyright page is the formal AI-use statement, so it should be accurate too.

### NEW-fm-2 — preface, "the checkers caught most of them" (`frontmatter_preface.tex:73`, os_queue item 12)

OS asked to revisit the sentence once there is a measurement and to state only what was measured. Version 2 has one:
the outside review of v1 and the triage counts of real errors. What should replace the sentence?

1. **Recommended:** a measured sentence, filled in after the v2 editing from the confirmed counts in the reply
   letter. For example: "The agents made mistakes. Their checkers caught many of them; an independent review of
   version 1 then found N errors and M smaller problems in its 630 pages, which version 2 corrects." N and M are the
   confirmed counts, not the reviewer's ratings. Keep the nitrogen dioxide example.
2. Delete "and the checkers caught most of them" and keep the rest. It is safe, but it gives away the strongest
   evidence the book has.
3. Keep it as is. Not recommended: it is the unmeasured claim OS flagged.
