---
name: freelance-proposal-from-client-message
description: Paste a client enquiry plus your services, rate and timeline; get back a scoped proposal with the need restated, scope included and not included, your price and timeline copied exactly, three clarifying questions and a short follow-up message. Missing facts are marked [FILL IN: ...], never invented.
when_to_use: When a freelancer or solo consultant pastes a client enquiry and wants a scoped proposal reply instead of a vague chat message.
allowed-tools: []
version: 1.0.0
---

# Freelance Proposal From a Client Message

## What it does

Paste the client's enquiry plus your services, your rate and your
timeline and get back **a scoped proposal draft**: the need restated,
scope included, scope not included, your price, your timeline, **three
clarifying questions** and **a short follow-up message** to send with it.

## Who it's for

Freelancers and solo consultants who lose work in slow, vague reply
threads. Nothing to install, no account: paste text in, get the proposal
back in about two minutes.

## How to use it

```text
client_message: <paste the enquiry>
services: <what you offer, separated by semicolons>
exclusions: <what is not included, optional>
rate: <your price, exactly as you want it shown>
timeline: <your delivery timeline>
```

## Gated stages

1. **Stage 1 — intake.** Restate only what the client asked for. If the
   rate or timeline is missing, mark `[FILL IN: ...]` and stop short of
   quoting — never guess a price or a date.
2. **Stage 2 — scope.** Split services into scope included and scope not
   included. Only proceed when both lists exist (exclusions may be a
   marked fill-in).
3. **Stage 3 — questions and follow-up.** Ask exactly three clarifying
   questions (finished result, source materials, approver/launch date)
   and write a follow-up message of at most 60 words.

## Hard rules

1. **Price and timeline come only from your input**, copied exactly.
   Absent, they become `[FILL IN: ...]` markers — never a made-up number.
2. **Invent nothing.** No invented client facts, results, testimonials
   or deadlines. Every number in the proposal must trace to the input.
3. Proposal at most 400 words; follow-up at most 60 words. Count them.
4. Scope not included is always shown, so the quote cannot quietly grow.

## Example session

Input (fictional sample, `sample_data/sample_input.txt`): copy for 2
landing pages plus a welcome email, rate $450 fixed, first draft in 5
business days. Output (verified dry run, full text in
`sample_data/expected_output.md`): a **116-word proposal** with scope
included 3 items, scope not included 3 items, price "$450 fixed" and
timeline "first draft in 5 business days" copied exactly, three
clarifying questions, a 32-word follow-up, 0 fill-ins; validator
0 errors. A minimal input with no rate or timeline produced 3 marked
fill-ins instead of invented numbers, also 0 validator errors.

## How it works

Fixed template plus number tracing, no model guesswork on price. The
package includes a deterministic Python 3 (standard library only) demo
of the same rules plus an independent validator that fails on any number
that does not trace to the input, unmarked missing facts, or word-limit
breaches.

```bash
python3 scripts/main_pipeline.py --input sample_data/sample_input.txt --json /tmp/proposal.json
python3 scripts/validate_output.py --input sample_data/sample_input.txt --json /tmp/proposal.json
# proposal_words=116 follow_up_words=32 scope_in=3 scope_out=3 questions=3 fill_ins=0 / 0 errors
```

## Honest limits

It drafts the proposal; it does not price your work, negotiate, or check
whether the scope is profitable. You must replace every `[FILL IN: ...]`
and read the draft before sending. Sample data is fictional and labelled.

## License

MIT — see `LICENSE`.
