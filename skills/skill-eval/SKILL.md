---
name: skill-eval
description: Test whether a change to a skill or prompt actually changes agent behaviour, with blinded candidates and a blinded judge, before releasing it.
argument-hint: "Which skill change do you want to test?"
disable-model-invocation: true
---
<!-- upstream: vendor/cursor-plugins/pstack/skills/poteto-mode @ e1cc03121a0e71129a4fb730d7c5528a0a3e43c8 -->

# Skill eval

You own the experiment design: frame it, blind it, run it, synthesize. The question is always the same: does the **variant** (the changed skill or prompt) make agents behave differently from the **baseline** (the current one), and is the difference the one we wanted?

## Blinding

Candidates are agents doing what looks like real work. They never learn they're being measured. These hold for every directory, file and prompt a candidate sees:

- Use project-shaped names a user might pick. None of these words appear: `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, `arena`, `baseline`, `variant`.
- The prompt states the goal the way a user would, never the meta.
- Ask for design notes in general terms. Asking a candidate which skills, principles or files it used cues the chain you're grading.
- Each candidate works alone. Nothing it sees mentions other runs.
- The judge knows it's judging, but sees each output only by a sanitized label: never a model name, and never which set it came from.

## Steps

1. **Frame.** Name the variant and the behaviour that counts as success. Write a rubric of 3 to 6 concrete criteria a reader can check in an output. The rubric goes to the judge only. Done when the success behaviour and every criterion are written down.
2. **Pick the models.** Find out at runtime which models this harness lets you give a subagent. Run candidates on the models the skill really runs on in practice, the same models in both sets, so the skill is the only difference between them. Run the judge on a model from a different family from every candidate and from you. Anything that only dispatches or collects results gets the cheapest model available. If no other family is available for the judge, use a different model, and say in the reply that the judge shares a family. Done when each role has a model.
3. **Set up sanitized environments.** Give each candidate its own scratch directory outside this repo, such as under your scratchpad. Put the baseline skill in place for one set and the variant for the other, where this harness loads skills from, so the candidate finds it the way a user's agent would. Plant the context an organic task would have: a project skeleton, the other skills it would naturally read. Done when every directory passes the blinding list.
4. **Write one organic prompt.** What a user would type for work that should exercise the skill. Every candidate gets the same prompt, word for word.
5. **Run the candidates.** Start every candidate in one message as background subagents, at least two per set, each in its own directory. If a candidate produces nothing, carry on without it and note the dropout. Done when every candidate has finished or dropped out.
6. **Run one blinded judge.** Shuffle the outputs from both sets under neutral labels, and keep the key to yourself. Start one read-only judge with the rubric and the labelled outputs. It scores every output against every criterion on one scale, in a single pass, and says which outputs best meet the success behaviour.
7. **Grade the chain from transcripts.** Use the harness's own transcript for each candidate you started, and read nothing else: never search across projects or sessions for transcripts, since that reads private chats from unrelated work. Grade chain-following from the files each candidate actually opened and the shape of its output, never from what it says it did. If the harness keeps no transcript you can reach, grade from the output alone and say so.
8. **Read every output yourself,** end to end. Unmask the labels and compare your reading with the judge's. Where you disagree, a model is biased or the rubric is ambiguous; work out which. Done when you can say, criterion by criterion, whether the variant set beat the baseline set.

## Reply

Keep it short: the variant under test, the rubric, a line per candidate, the judge's verdict, your synthesis, and a recommendation to promote the variant or not, with the reason. Give the scratch directories' paths so I can read the outputs myself.
