# commerce-change-coupling

Do two business areas of an online shop that *look* independent change together in practice?

Discounts and orders often live in separate folders, as if they were independent. If a change to discounts usually needs a change to orders as well, the folders do not mark independent areas. This repository counts that in the public history of six open source commerce systems.

## Question and rule (written before the measurement)

For each repository, among commits from 2022-12-28 to 2026-12-28:

- `promotion → order`: of the commits that touch promotion code, the share that also touches order code (cart, checkout and order)
- `catalog → order`: of the commits that touch product code, the share that also touches order code

Both shares have the same target, so an order area that changes often raises both. The statement "discounts change together with orders more than products do" **holds** in a repository when it has at least 20 commits in each of the two areas and the first share is at least 10 points higher.

Saleor was looked at before this rule was written (with a different script), so it is reported but not counted. The statement is used only if it holds in at least 4 of the other 5 repositories in the main setting (single commits, at most 30 files). The other settings (10 and 100 files, first-parent history) check whether the choice of setting decides the answer.

## Result: the rule was not met

Run [52297410447](https://github.com/linto-dev-lab/commerce-change-coupling/actions/runs/52297410447), tables in `results/52297410447/summary.md`. In the main setting the statement holds in 3 of the 5 counted repositories (Medusa, Shopware, Bagisto) and not in Sylius and Magento. The rule asked for 4, so **the general statement is not used**. With first-parent history it holds in 4 of 5, so the answer also depends on what is counted as one change.

What the same table does show, read after the measurement:

- The share of discount commits that also touch order code ranges from 11% to 47%. The same two areas are cut very differently from system to system.
- The share of discount commits that also touch warehouse code is between 1% and 8% in all six.

### What the shared commits were about (added after the measurement)

For Saleor, the subject of every shared commit was read, plus the description and file list of 17 unclear ones, and each commit was put in one of two groups in `results/saleor-shared-commits.csv`: `rule` when it is about how discounts work in a checkout or order (or how stock is allocated to an order), and `other` for everything else, such as typing, lint, dependency updates, replicas and API filters. One reader did this, so treat it as a rough split.

| pair | shared commits | about a rule between the two | other |
| --- | ---: | ---: | ---: |
| discount and order | 51 | 25 | 26 |
| warehouse and order | 13 | 3 | 10 |

So a high share alone is not a reason to merge two areas. Read the commits first.

## How files are assigned

One file belongs to at most one area, decided by the words in its directory names (`measure.py`). A promotion word anywhere in the path makes it promotion, then a warehouse word makes it warehouse, and otherwise the deepest order or catalog word decides. So `Promotion/Cart/…` is promotion only, which keeps the folder layout from creating the link. Tests, migrations, translations, documents and front ends are not counted. Merge commits are not counted in the main setting.

## Run it

`Actions → measure → Run workflow`, or locally: `./run.sh` (needs git and Python 3.12+; it clones only the history, not the file contents).

## What this cannot say

- A shared commit is not proof of a business link. It can also come from how the code is written or how people commit.
- It does not say where a boundary *should* be. It only shows where a boundary in the folders is crossed often.
- Folder names are used as they are. An area hidden in another folder is missed.
- Six repositories were chosen because their folders are named after business areas. They are not a random sample.
