# Expected output (verified dry run, fictional sample)

```text
# Proposal draft

## What you asked for

We need copy for 2 landing pages for our booking app and a short welcome email. Tone should be friendly, not salesy.

## Scope included

- landing page copy for 2 pages
- 1 welcome email
- 1 round of revisions

## Scope not included

- design work
- sending the email
- ongoing social posts

## Price

$450 fixed

## Timeline

first draft in 5 business days

## Three clarifying questions

- What does a finished, approved result look like on your side?
- Are there source files, logins, or brand materials I should use?
- Who gives final approval, and is there a fixed launch date?

## Short follow-up message

Hi, thanks for the details. I have scoped the work above with price and timeline, plus three short questions so nothing is guessed. Happy to adjust the scope if anything is off.

proposal_words=116 follow_up_words=32 scope_in=3 scope_out=3 questions=3 fill_ins=0
```

Validator: `python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/freelance-proposal-from-client-message.json` -> 0 errors.
