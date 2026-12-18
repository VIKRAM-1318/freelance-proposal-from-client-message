# Freelance Proposal From a Client Message

Paste a client enquiry plus your services, rate and timeline and get back
**a scoped proposal draft** — scope in, scope out, your exact price and
timeline, three clarifying questions and a short follow-up message.

Free skill by **Vikram R** (GitHub:
[VIKRAM-1318](https://github.com/VIKRAM-1318)). Nothing to install: paste text in, get a finished
proposal back.
Agensi: https://agensi.io/skills/freelance-proposal-from-a-client-message
GitHub: https://github.com/VIKRAM-1318/freelance-proposal-from-client-message

## The problem

Most freelance enquiries die in vague replies: no scope boundary, a price
with nothing attached to it, and unasked questions that become disputes
later. This skill forces the boring parts — scope out, exact price,
exact timeline, three questions — into every reply, and refuses to
invent a number you did not give it.

## Before / after (real verified sample)

Before — fictional sample (`sample_data/sample_input.txt`):

```text
client_message: We need copy for 2 landing pages for our booking app and a short welcome email. Tone should be friendly, not salesy.
services: landing page copy for 2 pages; 1 welcome email; 1 round of revisions
exclusions: design work; sending the email; ongoing social posts
rate: $450 fixed
timeline: first draft in 5 business days
```

After — verified dry run (full text: `sample_data/expected_output.md`):
a **116-word proposal** — need restated, scope included 3 items, scope
not included 3 items (design work, sending the email, ongoing social
posts), price "$450 fixed", timeline "first draft in 5 business days",
three clarifying questions and a 32-word follow-up. 0 fill-ins, and an
independent validator confirms every number traces to the input:
**0 errors**. With rate and timeline removed, the same run marks
3 `[FILL IN: ...]` spots instead of inventing a price.

## Run it

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/proposal.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/proposal.json
```

Python 3 standard library only. Sample data is fictional and labelled.

## License

MIT — see `LICENSE`.
