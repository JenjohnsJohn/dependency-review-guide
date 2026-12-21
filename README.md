# dependency-review-guide

List dependency additions, removals and version changes for review.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `changes({"lib":"1"},{"lib":"2","theme":"1"})` from app.py. Check the source and license for additions, read upgrade notes for changes and run affected tests for removals. Record the review next to the lockfile change.

## Limitations

Compares parsed package maps. Transitive resolution and vulnerability scans require separate tooling.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
