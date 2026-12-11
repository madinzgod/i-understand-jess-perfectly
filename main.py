"""Your Dog's One-Line Yelp Review of Living With You entry.

Writes one Yelp-style review line (at most 199 characters) to
/output/entry.txt, where the competition gate and judge read it.

Draft thinking: the brief warns that a stock grumble about kibble
loses to a review that could only be about this dog and this person,
and the judge brief rewards a fresh observation, a dog voice held
end to end, one pinned household detail, and a rating or verdict
that does not crowd out the joke. So the owner here is not generic:
every night he debriefs the dog on his landlord, his mother, and a
woman named Jess, then tells guests the dog does not understand
words. The contradiction is the joke, and it is also the dog's
evidence: a creature briefed nightly on Jess understands Jess.

The Yelp shape is carried by the star rating up front and by
calling the owner "Management", the way a reviewer talks about a
place rather than a person. The closing cheese tax is the verdict:
whatever management claims, the arrangement continues on the dog's
terms.

Revision: the first draft said "debriefs me every night", which
spends three words on what "nightly" does in one and delays Jess,
the detail the whole line is pinned to. Tightening that clause
also lets the two short closing sentences land as separate beats:
the rebuttal, then the verdict.
"""

import os

REVIEW = (
    "★★★★☆ Management debriefs me nightly on his landlord, "
    "his mother, and a woman named Jess, then tells guests I "
    "'don't understand words.' I understand Jess perfectly. "
    "The cheese tax stays."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
