# Repository Maintenance

## Regenerating Documentation Assets
Run the Python standard-library generator from the repository root:

```bash
python scripts/generate_readme_assets.py
```

This deterministically updates:
- `assets/readme/banners/title-{dark,light}.svg`
- `assets/readme/statistics/stats-{dark,light}.svg`
- `assets/readme/statistics/lang-{dark,light}.svg`
- `assets/readme/cards/topic-*-{dark,light}.svg`
