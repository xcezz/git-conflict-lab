TL;DR: How do feature branches get back into `master`?


## 1. Merge Commit (`git merge --no-ff`)

The branch lands with an explicit merge commit; branch history stays intact.

| Pros | Cons |
|------|------|
| Truthful history - shows what really happened | History gets noisy with many parallel branches |
| No history rewriting → safest option | WIP commits ("fix", "typo") land in master |
| Easy to revert a whole feature (`git revert -m 1`) | Git Graph = Guitar Hero |



## 2. Rebase + Fast-Forward

Branch is rebased onto `master`, then merged without a merge commit → perfectly linear history.

| Pros | Cons |
|------|------|
| Clean, linear, readable history | Rewrites history - dangerous on shared branches |
| `git bisect` / `git log` work beautifully | Force-push hell; requires discipline |
| Conflicts resolved early, on the branch | Loses info about parallel work |

**Use when:** experienced, strictly **one person per branch**, linear history is a real priority.

## 3. Squash Merge

The whole branch collapses into a single commit on `master`.

| Pros | Cons |
|------|------|
| Master reads like a changelog (1 commit = 1 feature) | Loses commit granularity within a feature |
| WIP noise disappears | Branch is unusable afterwards - must be deleted |
| Conceptually simple | Encourages oversized features if branches live long |

---

## Syncing

Most merge pain doesn't come from the landing strategy - it comes from branches drifting away from `master` for too long. Two ways to stay in sync while working:

- `git merge master` into your branch → safe, but a bit of merge-back noise
- `git fetch` + `git rebase origin/master` → clean, but **only on branches you alone push to**


## Safety Net

- [Oh Shit, Git!?!](https://ohshitgit.com/en)


## Suggestions

1. **Merge commits** (`--no-ff`) for features into `master`
2. **Sync** your branch from `master` at least daily and always before handing over for review
3. **One branch, one owner** - never rebase a branch someone else pushes to