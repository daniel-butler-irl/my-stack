# Philosophy

What I think about how I work, and why. Agents keep this up to date from what I tell them, through the [`record-philosophy`](skills/record-philosophy/SKILL.md) skill, so I don't have to repeat myself. Each stance has my reasoning and the date I stated it. When I change my mind, the old view moves to **Superseded** instead of being deleted.

New skills should fit what's here. When one doesn't, either the skill changes to match, or I decide this file is wrong and it gets updated with my new reasoning.

## Building the stack

### I pick and choose skills from other people's frameworks, then make them my own

- **Why:** "I don't follow any one skill framework. I pick and choose skills from other people's frameworks when I need them or when they fit how I work, then tweak them for my own use." (README)
- **Since:** 2026-11-16

### Matt Pocock's skills are my base

- **Why:** "His philosophy aligns more to mine." In particular, he keeps design decisions with the human while giving agents more freedom to run the work.
- **Since:** 2026-11-16

### My philosophy is recorded, not repeated

- **Why:** So I "don't have to keep telling you over and over again". There should be one document of my thoughts on the workflows and why we do things the way we do them.
- **Since:** 2026-11-16

### I judge a tool by its author's experience, not by stars or repo age

- **Why:** "I trust uncle bob he is an industry veteran and I don't weigh his contributions on stars or repo age." Said when choosing Uncle Bob's crapper, dryer and mutator over older, better-known tools.
- **Since:** 2026-11-16

### Agents find out who wrote a skill, and weigh its ideas by the author's experience

- **Why:** "Understand the authors of the skills and take that into account when trusting or dismissing ideas that they have. Not all engineers are equal." Said after an agent dismissed Addy Osmani's frontend skill as generic without checking that frontend, performance and accessibility are his field from over 14 years leading Chrome developer experience at Google.
- **Since:** 2026-11-29

### This stack is my toolbox as a senior engineer

- **Why:** "The personal skill repo is my toolbox that I bring into enterprise environments, like a trades person that has their own custom tools and brings them on site. I believe developers now need these toolboxes that they bring and modify and hone over time in their working environments. That's why it's a personal skills repo. but it is for enterprise development work." "We don't need to say this is a stack for enterprise work. This is my toolbox. as a senior engineer." "The idea here is this is a toolbox for any engineering work I'm doing. So don't make assumptions on the work that I'm doing beforehand." Said when an agent suggested skipping frontend, accessibility, performance and browser skills unless I do UI work.
- **Since:** 2026-11-27

### Skills stand on their own and carry every rule they need

- **Why:** The skills are what travel into other repos. My own agent instruction files say how to work on the skills; they know about the skills, but the skills never know about them, and this file never points at them either.
- **Since:** 2026-11-29

### When a skill comes from an upstream that works for a lot of engineers, I trust its size and shape

- **Why:** "I trust Matt. If it works for him and the thousands of engineers that use it, then I think it's okay." Said when deciding not to split `wayfinder`, which is about the same size as Matt's upstream copy.
- **Since:** 2026-11-29

## Agents and design decisions

### Agents suggest architecture; I make the final decision

- **Why:** "The agents should be suggesting architecture patterns and making suggestions but the user makes the final decisions." This follows Matt Pocock's approach: I own the interface, the agent owns the implementation.
- **Since:** 2026-11-16

### Once the intent is nailed down, the agent works without me

- **Why:** "Once the intent is finally nailed down with full documentation and decisions are made the agent should be able to work autonomously without input from the user."
- **Since:** 2026-11-16

### A design decision nobody settled gets parked, not decided and not a full stop

- **Why:** not stated yet. I chose this over stopping the whole run, and over letting the agent decide and log it: park the piece that depends on the decision, carry on with the rest, and bring every parked decision to me together.
- **Since:** 2026-11-16

### Agents still stop before anything hard to undo

- **Why:** not stated yet. I kept this even for fully autonomous runs: pushing to a shared branch, deleting data, migrations, and anything outside the repo wait for me.
- **Since:** 2026-11-16

### Outdated ADRs get deleted, not kept and marked superseded

- **Why:** "They'll be in the commit history still, so still accessible if really needed for an audit in the future." Said along with the evidence in mattpocock/skills#822: on a project with 72 ADRs, 11 were superseded or rejected but still read by agents, statuses were wrong both ways, and an agent reasoned from an ADR marked Proposed that had long since shipped.
- **Since:** 2026-12-03

## How agents run the work

### The main thread never edits files and never makes me wait; all work runs in subagents

- **Why:** To keep the main context window from getting polluted. "The user should never be waiting on the main thread to do research or run tools." The thread I start in stays available for me to talk to.
- **Since:** 2026-11-27

### Each subagent gets the cheapest model and effort that can do its job, chosen by the main thread from what it finds available

- **Why:** To "size the task for the right size model so we're not wasting money." "The main thread should know what models are available to it. I don't want to maintain a list." Even a one-line change goes to a subagent: one on "something like haiku for a one line change should not take long or is not much of a ceremony."
- **Since:** 2026-11-27

### Subagents' questions come to me through the main thread, and my answer goes back to the same subagent

- **Why:** The main thread is my one place to talk to the agents. The same worker gets the answer because it "already has the context and is just waiting on guidance. We do not want a fresh worker starting fresh to complete a task."
- **Since:** 2026-11-27

### Conversations with me stay in the main thread

- **Why:** "The main thread is a single point of contact for the user so they do not need the cognitive load of switching between lots of agents." This covers the playback, grilling and design questions.
- **Since:** 2026-11-27

## How agents talk to me

### Agents keep replies short

- **Why:** "Walls of text are skimmed by users and not fully read." Said after agents kept presenting walls of text in brainstorms, playbacks and finish reports.
- **Since:** 2026-11-17

### Agents show me what they mean with pictures, not walls of text

- **Why:** "I don't like when the agents present the user with a wall of text and I think that's what ShowMe is going to be trying to solve. It's trying to give a visual representation of what the agent is trying to get across as humans are able to visualize better than they can read walls of text. this keeps the chat engaging. and helps prevent rubber stamping from fatigue." I chose to borrow from Dex Horthy's show-me skill rather than add it: "I don't think we need to implement ShowMe. I do think though when talking to the user we should adopt some of the practices from ShowMe."
- **Since:** 2026-11-27

### When I'm overwhelmed, agents take one thing at a time and give all the context for it in the same reply

- **Why:** Agents "ask a question without giving the context as it had given the context previously in the chat, which could be like many pages up that the user misses." So "slow down should do one thing at a time and give all the context for that thing, but it shouldn't present the user with a big wall of text. it should use diagrams and explain simply." Said when adding `slowdown`, for "when the user is feeling overwhelmed by the amount of information being presented".
- **Since:** 2026-11-29

## Code quality

### Quality gates are recommended when a repo needs them, then enforced; they're never forced on every repo

- **Why:** "Because the gates are optional you wouldn't need them for every repository. It should recommend the gates when needed and when they are needed then we build in agent hooks to enforce them." For example, "a simple script written in Golang probably doesn't need a crap score."
- **Since:** 2026-11-16

### Agents don't write comments in code, except what pstack's keep list allows

- **Why:** Agents litter code with comments, and those comments send later agents off in the wrong direction. "I want to ensure that we have something that stops the agents writing comments in the code." I chose pstack's keep list (legal headers, public API docs, behaviour forced by something external, issue or RFC links) over allowing any why-comment.
- **Since:** 2026-11-16

## Implementation and verification

### Verification means hard gates and checking the actual application

- **Why:** not stated yet. In my words: "hard gates and verification of that actual application".
- **Since:** 2026-11-17

## Prototypes and specs

### Prototype code is never merged; the spec is the output

- **Why:** "We vibe code a prototype, and once we're happy with it, that code lives in a branch and never gets merged into main. We don't use that code. We base a spec on what we vibe coded. That way we don't need to spec everything out up front: we vibe code it and see how we feel about different features, interfaces, etc. No tests or anything like that in the vibe prototype." "We don't expect the implementation to be correct in the prototype. It's just the ideas thrown together." (issue #30)
- **Since:** 2026-11-17

## Superseded

Nothing yet.
