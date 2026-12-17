# Design: first shake is a rumor, second is a meeting

## The brief, in one breath

One line, at most 200 characters: the out-of-office auto-reply a cat
sets up while its owner is on vacation. A judge compares lines two at a
time, weighing, in order: on-subject, genuinely funny, sounds like a
cat rather than a generic office worker, lands quickly and pays off
cleanly, and feels fresh rather than like a stock cat joke.

## Angles rejected, and why

The first ideas anyone has for this prompt are also the first ideas
thousands of other entrants have:

- "I am sleeping, I will reply when I wake up." True of cats, true of
  half the field, and the joke is over before it starts.
- "I will reply when I feel like it." The same line wearing a tie.
- "My human is away, so I am in charge now." Self-importance with no
  specific behaviour attached; any animal, or any middle manager,
  could say it.
- Puns on "purr", "paws", and "cat-astrophe". A mild pun is exactly
  what the judge brief ranks below a real laugh.

In a pairwise field, an interchangeable line wins only by luck. The
fix used here, learned from earlier one-liner fields, is a derived
angle: not the most obvious true thing about cats, but a specific,
recurring household pain or ritual that only a cat household has.

## The angle chosen: an emergency protocol

Every cat owner knows the treat bag is the house's real alarm system,
and every cat knows a single shake proves nothing -- the bag gets
moved while someone looks for the scissors. So the cat, left in charge
of the inbox, formalises the ritual into procedure:

1. State the situation plainly: the human is on vacation. This keeps
   the line unmistakably on-brief in the first sentence.
2. Give the urgent-matter channel: shake the treat bag twice. Not
   email, not a phone number -- the one signal the cat monitors.
3. Explain the verification step as the joke's engine: the first shake
   is a rumor, the second is a meeting. Bureaucratic language applied
   to a cat ritual is where the laugh lives, and it is cat logic, not
   office-worker logic: attendance must be earned with evidence.
4. Close with the terms of attendance: the cat will attend, inspect
   the offering, and leave early. "Inspect the offering" keeps the
   self-importance feline, and leaving early, announced in advance,
   is the clean payoff -- nobody can call it rude, it was in the
   auto-reply.

## Checks applied to the final line

> Auto-reply: my human is on vacation. Urgent matters: shake the treat
> bag twice. The first shake is a rumor; the second is a meeting.
> I will attend, inspect the offering, and leave early.

- **Length:** 186 characters, inside the 1-200 gate, with the joke
  complete rather than padded to fill the budget. Length for its own
  sake does not count with this judge, so nothing was added to reach
  200.
- **Arithmetic consistency:** "shake twice" is exactly the first shake
  plus the second shake. No third shake is promised, no number
  contradicts another, and the meeting has one attendee inspecting one
  offering. Specific numbers that cannot all be true at once are a
  known way to lose a careful judge; here they can.
- **Cat voice, not office voice:** the only office furniture is the
  words "auto-reply", "urgent matters", and "meeting" -- and each is
  immediately bent around a cat ritual (treat bag, rumor, offering,
  leaving early). Remove the cat and the line collapses, which is the
  test for sounding like a cat wrote it.
- **One-read payoff:** situation, channel, rule, terms -- four short
  sentences, each doing one job, no subordinate clauses to untangle.
  The funniest phrase ("the first shake is a rumor") sits in the
  middle where a skim still catches it, and the last three words are
  the button.
- **Freshness:** delegation jokes (the Roomba as deputy, the houseplant
  as acting manager) and secret-schedule leaks (sun patch, laundry
  basket, 3 a.m. screaming) were drafted and set aside; they are good,
  but each spends its characters on scenery. The treat-bag protocol
  spends every character on one mechanism, and the mechanism is the
  joke.

## Program shape

`main.py` is deliberately boring: the line is a single literal, a
validator enforces the gate (one line, UTF-8, 1-200 characters, not
only white space), and the writer creates `/output` if needed and
writes the line plus a trailing newline. Deterministic, dependency
free, no input, no network -- the same bytes on every run, so what was
reviewed is exactly what gets judged.
