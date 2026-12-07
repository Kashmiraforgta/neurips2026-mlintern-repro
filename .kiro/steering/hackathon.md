# NeurIPS 2026 Reproduction Hackathon rules

- Each paper lives in papers/<arxiv-id>/ with: run.py (one script, start to finish),
  requirements.txt (pinned), results.md (paper number vs our number), logs/, VERDICT.md.
- Run all GPU work on Modal via `modal run`. Never assume a local GPU.
- Log metrics with Trackio (`trackio.init(project="<arxiv-id>")`).
- Keep logs of EVERY run, including failed ones. Never delete logs.
- Be honest about scale: record any reduced steps, data, or seeds in results.md.
- Never write tokens, API keys, emails, or home-folder paths into any file or log.
- Load secrets only from environment variables or Modal secrets.
- Before finishing, everything must be publishable to a public Hugging Face Space.
