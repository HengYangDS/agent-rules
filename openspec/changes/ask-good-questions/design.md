# Design

## Context

`rules/reply-form.md` already asks the agent to look things up first, ask one blocking question at a time,
give numbered options with the deciding difference, lean to one and say what it does without an answer. The
owner asked how to ask a good question and reported that agents' questions were hard to answer or decide on.

## Goals / Non-Goals

**Goals:** a question that carries the decision and not the work, and a typo or slip in the owner's words
that is either corrected or confirmed before action.

**Non-Goals:** replacing the existing question section, the decision layout or the owner-words mechanism;
adding a spell-checking tool (spelling checkers miss real-word slips such as 如果 for 如何).

## Decisions

- The additions sit in the existing question section, beside the rules they extend, rather than in a new
  document.
- The research behind them: Decision Quality (Spetzler, Winter and Meyer, 2016) for questions that frame the
  decision and carry real options; LLM clarification-question studies (arXiv 2605.25284, 2410.13788,
  2507.21285) showing models under-ask and that selective asking reduces errors; and the installed `grilling`
  and `interview-me` skills, which already ask one decision at a time with a recommended answer.
- A slip in the owner's words is corrected in the reading, never in the record: the record keeps the
  owner's words verbatim.

## Risks / Trade-offs

- A rule is only as good as its use; the next questions and confirmations show whether it changes what
  agents write.
