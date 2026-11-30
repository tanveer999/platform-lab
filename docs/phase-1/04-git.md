# Exercise 4: Git beyond add / commit / push

**Goal:** recover from any Git mistake without panicking or searching.
**Time:** ~1 week, practised in a throwaway clone of this repo

## Drills (do each one, then write one line in your own words on what happened)

- [ ] **Interactive rebase:** make 5 messy commits on a branch, then `git rebase -i main` to squash, reorder, and reword them into 2 clean commits
- [ ] **Fixup workflow:** `git commit --fixup <sha>` + `git rebase -i --autosquash`
- [ ] **Cherry-pick:** move one fix from a feature branch to `main` without the rest
- [ ] **Bisect:** introduce a bug somewhere in 10 commits, then find it with `git bisect run make test`
- [ ] **Reflog rescue:** `git reset --hard HEAD~3`, then get the commits back using `git reflog`
- [ ] **Conflict:** create a conflict on the same lines in two branches and resolve it during a rebase (`git rebase --continue` / `--abort`)
- [ ] **Undo a pushed commit safely:** `git revert`, and know why you shouldn't rewrite shared history
- [ ] **Stash:** `git stash push -m`, `stash list`, `stash pop` vs `apply`

## Repo hygiene (do this on GitHub, and on GitLab at work)

- [ ] Protect `main`: require a PR, require status checks (after exercise 5), block force-push
- [ ] Add `.github/CODEOWNERS`
- [ ] Write `docs/mr-review-checklist.md`: what you check when reviewing a teammate's MR

## Notes / what I learned
