"""Exact count-based Bayes updates for two fictional inboxes."""

from dataclasses import dataclass
from fractions import Fraction

MESSAGES = frozenset(range(1, 1001))


@dataclass(frozen=True)
class Inbox:
    scams: frozenset[int]
    flags: frozenset[int]

    @property
    def normal(self):
        return MESSAGES - self.scams


RARE = Inbox(frozenset(range(1, 21)),
             frozenset(range(1, 19)) | frozenset(range(201, 250)))
COMMON = Inbox(frozenset(range(1, 201)),
               frozenset(range(1, 19)) | frozenset(range(21, 183))
               | frozenset(range(201, 241)))
RARE_FLAGGED_WITH_LINK = frozenset(range(1, 13)) | frozenset(range(201, 208))


def scam_share(inbox, evidence_ids):
    """Return scam count, evidence count and exact conditional scam share."""
    evidence = frozenset(evidence_ids)
    if not evidence or not evidence <= MESSAGES:
        raise ValueError("evidence must be a nonempty subset of message IDs")
    scam_count = len(inbox.scams & evidence)
    return scam_count, len(evidence), Fraction(scam_count, len(evidence))


def bayes(prior, evidence_given_scam, evidence_given_normal):
    """Compute the same conditional probability from exact likelihoods."""
    prior, hit, false_alarm = map(Fraction, (prior, evidence_given_scam, evidence_given_normal))
    if not all(0 <= rate <= 1 for rate in (prior, hit, false_alarm)):
        raise ValueError("probabilities must lie in [0, 1]")
    scam_and_evidence = prior * hit
    evidence = scam_and_evidence + (1 - prior) * false_alarm
    if evidence == 0:
        raise ValueError("conditional probability requires positive evidence probability")
    return scam_and_evidence / evidence


if __name__ == "__main__":
    print("Fictional 1,000-message inboxes")
    for label, inbox, selected in (("Rare, flagged", RARE, RARE.flags),
                                   ("Common, flagged", COMMON, COMMON.flags),
                                   ("Rare, flagged with a link", RARE, RARE_FLAGGED_WITH_LINK)):
        scams, total, share = scam_share(inbox, selected)
        print(f"{label}: {scams} scam + {total-scams} normal, "
              f"{scams}/{total} scam (about {float(share):.0%})")
