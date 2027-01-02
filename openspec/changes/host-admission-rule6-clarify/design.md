# Design

## Context

The 2027-01-02 review of the ten host admission rules found rule 6's last sentence read as an
exemption for GitLab pushes. The record has the four incidents and their readings.

## Goals / Non-Goals

**Goals:** rule 6 says in one reading what the first sentence already requires: a GitLab pipeline's
guest jobs are covered by a ticket until the last one ends.

**Non-Goals:** changing any other rule; changing what a GitHub hosted run requires.

## Decisions

- Keep the first sentence as it is and rewrite only the last: "A ticket for a push to GitHub is
  released when the push returns; the hosted run's result is read outside any ticket. A push to
  GitLab whose pipeline runs jobs on this host's guests keeps its ticket until the pipeline's last
  guest job has ended."
- The review-date sentence moves to reviewed 2027-01-02, next 2027-01-16, keeping the fourteen-day
  interval the 2026-12-19 ruling set.
- The wording follows the 2026-12-19 ruling's intent (the push-return release is for a hosted
  GitHub run) and the rule's existing first sentence.

## Risks / Trade-offs

- A session whose GitLab push starts a pipeline must now queue or keep a ticket until the last
  guest job ends; some scripts released at push return and will need a guard ticket, as data
  department recruitment already did after the 2026-12-20 incidents.
