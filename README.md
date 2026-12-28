# commerce-change-coupling

Do two business areas of an online shop that *look* independent change together in practice?

Discounts and orders often live in separate folders, as if they were independent. If a change to discounts usually needs a change to orders as well, the folders do not mark independent areas. This repository counts that in the public history of six open source commerce systems.

## Question and rule (written before the measurement)

For each repository, among commits from 2022-12-28 to 2026-12-28:

- `promotion → order`: of the commits that touch promotion code, the share that also touches order code (cart, checkout and order)
- `catalog → order`: of the commits that touch product code, the share that also touches order code

Both shares have the same target, so an order area that changes often raises both. The statement "discounts change together with orders more than products do" **holds** in a repository when it has at least 20 commits in each of the two areas and the first share is at least 10 points higher.

Saleor was looked at before this rule was written (with a different script), so it is reported but not counted. The statement is used only if it holds in at least 4 of the other 5 repositories in the main setting (single commits, at most 30 files). The other settings (10 and 100 files, first-parent history) check whether the choice of setting decides the answer.

## How files are assigned

One file belongs to at most one area, decided by the words in its directory names (`measure.py`). A promotion word anywhere in the path makes it promotion, then a warehouse word makes it warehouse, and otherwise the deepest order or catalog word decides. So `Promotion/Cart/…` is promotion only, which keeps the folder layout from creating the link. Tests, migrations, translations, documents and front ends are not counted. Merge commits are not counted in the main setting.

## Run it

`Actions → measure → Run workflow`, or locally: `./run.sh` (needs git and Python 3.12+; it clones only the history, not the file contents).

## What this cannot say

- A shared commit is not proof of a business link. It can also come from how the code is written or how people commit.
- It does not say where a boundary *should* be. It only shows where a boundary in the folders is crossed often.
- Folder names are used as they are. An area hidden in another folder is missed.
- Six repositories were chosen because their folders are named after business areas. They are not a random sample.
