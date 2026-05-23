# Branch Protection – AccessLearn

## Why Branch Protection Matters

Branch protection rules help maintain code quality and project stability.

The following rules were enabled for the `main` branch:

- Pull request reviews required
- Status checks must pass before merging
- Direct pushes disabled

---

## Benefits

### Code Quality
All code changes must pass automated tests before merging into the main branch.

### Collaboration
Pull requests allow review and discussion before changes are accepted.

### Stability
Preventing direct pushes reduces the risk of breaking the application.

### Continuous Integration
GitHub Actions automatically runs tests whenever code is pushed or a pull request is created.