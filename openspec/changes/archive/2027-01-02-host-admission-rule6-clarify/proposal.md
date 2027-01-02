# Proposal

## Why

Rule 6 carries two sentences that disagree for a GitLab push: a GitLab pipeline whose jobs run on
this host's guests "starts under one ticket and holds it until its last guest job has ended", and
"a ticket for a push to a hosted forge is released when the push returns". The 2026-12-19 review
added the second sentence so that a GitHub hosted run's result is read outside any ticket; it did
not exempt GitLab. Four recorded incidents read it as an exemption and let a dev-publish ticket go
at push return while the GitLab pipeline's guest job ran with no ticket: tickets 98456 and 64509 on
2026-12-20, 83827 on 2026-12-21, and the aigw-cli publish on 2026-12-31.

## What Changes

- The last sentence of rule 6 names GitHub for the push-return release, and states that a push to
  GitLab whose pipeline runs guest jobs keeps its ticket until the pipeline's last guest job has
  ended.
- The closing sentence records the 2027-01-02 review of all ten rules and sets the next review on
  2027-01-16, fourteen days on.

## Capabilities

None: this changes the host admission rules, not a capability the repository delivers.

### New Capabilities

None.

### Modified Capabilities

None.

## Impact

- `rules/AGENTS.md` only.
