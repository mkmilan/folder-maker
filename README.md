# Folder Builder (Local)

Small local web UI to create a directory tree like:

```
<base>/<dir_name>/WP<wp-number>/{before,cut,machine,final}/BS<range>
```

## Run

```
python3 src/server.py
```

Then open `http://localhost:8000`.

## Inputs

- Base path: where the top-level folder will be created.
- Directory name: top-level folder name.
- WP number: digits used for `WP` exactly as entered (no padding).
- BS start number: digits used for the first `BS...` exactly as entered; subsequent folders increment numerically.
- BS count: how many `BS` folders to create in each of the four folders.

Example: start `100043445`, count `3` creates `BS100043445`, `BS100043446`, `BS100043447` in each of `before`, `cut`, `machine`, `final`.
