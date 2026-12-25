# IT Training Plan Template

A simple, sample-only template for planning IT training for a small team:
what topics to cover, who each session is for, and whether it is planned,
scheduled, or done.

![Sample / Demo diagram](docs/diagram.png)

## What this is

- A CSV tracker (`it-training-plan-template.csv`) with sample rows only.
- A short guide in `docs/training-plan-guide.md`.
- A starter Python script that summarises the tracker by category,
  audience, and status.

## How to use

1. Copy the CSV and replace the sample rows with your own topics.
2. Keep one row per training session or topic.
3. Run the summary script:

   ```bash
   python3 scripts/training-summary.py it-training-plan-template.csv
   ```

## Sample / demo note

This is a starter learning template with invented sample data only.
It contains no real company data, no real employee records, and makes
no claim of production use. Scripts here are starter learning templates,
not production tools.

## License

MIT — see `LICENSE`.
