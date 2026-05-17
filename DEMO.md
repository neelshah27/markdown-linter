# Demo 4: GitHub Action posting a PR comment

## What the demo shows

A PR is opened. The Verdict GitHub Action runs against the diff. The action
posts a comment on the PR listing every finding with deep links to the lines.

This repo is already wired:
- main has 2 clean commits.
- `demo-pr` branch has 1 commit that introduces a lie-heavy `links.py`.
- `.github/workflows/verdict.yml` triggers the action on PRs.

## One-time setup before recording

You need `gh` authenticated (or use the web UI). Pick a name for the repo,
e.g. `mdlint-verdict-demo`.

```bash
cd /Users/neelshah/IBM-BOB-Hack/demo-repos/markdown-linter

# verify the two branches exist locally
git branch
#   demo-pr
# * demo-pr   <- you are here after the build
#   main

# switch back to main before pushing
git checkout main
```

## Step-by-step push and PR playbook

Run these commands **in order**. They are idempotent enough that you can
re-run from the failing step if anything goes sideways.

### 1. Create the GitHub repo (public, no auto-init)

```bash
gh repo create mdlint-verdict-demo --public --source=. --remote=origin --description "Demo repo for verdict GitHub Action"
```

If you'd rather create it in the browser instead, do that, then:

```bash
git remote add origin git@github.com:<your-user>/mdlint-verdict-demo.git
```

### 2. Push main

```bash
git push -u origin main
```

### 3. Push the demo-pr branch

```bash
git push -u origin demo-pr
```

### 4. Open the PR

```bash
gh pr create \
  --base main \
  --head demo-pr \
  --title "add link extraction and duplicate-link rule" \
  --body "Adds a link extractor and a duplicate-link rule. Includes tests."
```

The PR URL prints to stdout. Open it in your browser - keep it on the right
side of your screen.

### 5. Watch the Verdict action run

```bash
gh run watch
```

Or refresh the PR page. The "Verdict / audit" check goes pending -> running -> success.

### 6. The bot comment appears

Once the action finishes (about 60-90 seconds on a fresh runner), reload
the PR page. The "github-actions" bot will have posted a comment titled
**"Verdict: LIED (9 findings)"** with one bullet per finding, each one a
clickable deep link to the exact line on the `demo-pr` branch.

## What the bot comment should contain

```
### Verdict: LIED

9 findings across 2 files. fail-on=never so this is informational.

dead_function (3)
- src/mdlint/links.py:8  _normalize_url never referenced  (0.90)
- src/mdlint/links.py:15 extract_links never referenced   (0.90)
- src/mdlint/links.py:27 check_duplicate_links never referenced (0.90)

hallucinated_api (2)
- src/mdlint/links.py:23 no attribute 'put' on dict       (0.85)
- src/mdlint/links.py:38 no attribute 'append' on set     (0.85)

vacuous_test (4)
- tests/test_links.py:4  test has no assertions           (0.90)
- tests/test_links.py:9  test only asserts on mocks       (0.80)
- tests/test_links.py:4  test does not call any new function (0.70)
- tests/test_links.py:9  test does not call any new function (0.70)
```

## Talk track

- "I open a PR, walk away, and the bot tells me whether the code I'm about to merge is lying. No third-party service. No API key. Just GitHub Actions."
- "Click any bullet -> opens the exact line on the PR branch."
- "We default to fail-on=never so the check stays green and informational. Flip to fail-on=lied to block merges."

## If you mess up and need to retry

```bash
# delete the remote repo
gh repo delete mdlint-verdict-demo --yes

# unset the remote
git remote remove origin

# start over from step 1
```
