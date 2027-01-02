> Ghosts: invisible specters often thought to be trapped between worlds, left to torment the living or act as a messenger from the beyond. They invoke fear because we can’t touch them, can’t see them, and we don’t fully understand their existence - much like the mysterious design decisions that often haunt your product. ([The Ghost of Decisions Past](https://52weeksofux.com/post/18016578806/the-ghost-of-decisions-past))
# why to keep a log

Have you ever suggested changing something, only to be told that there's probably a very good reason why it works the way it does?

Unfortunately, the person who knew that reason left the company three years ago.

We can leave things as they are indefinitely, or we can rediscover the reason the hard way.

Sometimes the most useful thing we can leave behind for someone else is a few sentences about what we were trying to accomplish, what we knew at the time and why we thought this was a reasonable way to go about it.

**When we preserve the reasoning behind a decision, we give future colleagues the opportunity to exercise their own judgement without having to reconstruct ours.**

# decisions without ownership

“We've been asked to run all changes past the art lead.”

Asked by whom? Does that include the change I'm about to make? Who could I talk to if I think we've overlooked something?



The person passing on a decision may have had very little say in it. It helps if they can point us to whoever made it. If a group made the decision together, they can explain their reasoning and let us know who can answer questions on their behalf.
# what to document

> Transparency doesn't mean sharing every detail. Transparency means providing the context for the decisions we make. (simon sinek)

A short record is particularly useful when the reasoning won't be obvious from the outcome alone. Consider these questions before adding an entry.

- **Who else is affected?** Will people need to change how they work?
- **What did we give up?** Were there several reasonable options?
- **What might change?** Did a tight deadline or an untested assumption influence our choice?
- **What will this commit us to?** Are we setting a precedent or making something difficult to reverse?
- **What did we decide last time?** Are we changing that decision or making an exception?

Temporary workarounds deserve particular attention. What would let us retire them? A favour we ask of someone in the week leading up to a release can quite easily become part of their job.

Routine, easily reversible choices rarely need their own entry. Sometimes a sentence explaining the reason next to the thing someone might want to change is enough.

# explaining the reasoning behind a decision

> Remember that every feature is there for a reason. Lead with the reason. (Mike Monteiro, Design Is a Job)

A guided tour of an interface tells people very little they couldn't already see for themselves. What's much harder to see is why we put a button there in the first place.

Much the same applies to a decision log. Consider three ways of explaining the same change.

| What we recorded | What a colleague might read |
| --- | --- |
| The decision | We added a confirmation dialog when deleting assets. |
| The goal | We added a confirmation dialog to reduce accidental deletions. |
| The trade-off | It's easy to overlook an asset in a large selection. Restoring it currently requires a programmer's help, so we decided it was worth interrupting artists to let them check the selection before deleting it. |

A year later, someone adds an undo feature. Artists can now restore accidentally deleted assets with a single keystroke.

Which of those entries would help us decide whether it's still worth interrupting them?

**A decision can become obsolete while the goal it was intended to serve remains perfectly valid.**

# the same applies to how we organize our work

We might inherit a weekly meeting, an approval process or a rule about who needs to be involved in certain decisions.

| What we do | What we originally wanted to achieve |
| --- | --- |
| Hold a weekly cross-team meeting | Discover dependencies before they become blockers. |
| Ask a senior artist to approve changes | Avoid expensive rework while we're still establishing the visual direction. |
| Ask two people to review every change | Catch mistakes in a particularly fragile system. |
| Route requests through team leads | Protect people from constant interruptions. |
| Ask for a written proposal before starting work | Give teams a chance to question an idea before we commit several of them to it. |

We can get very good at teaching new colleagues how to follow a process long after we've forgotten why we introduced it. When [[the hidden cost of complexity|revisiting an established practice]], it can help to ask ourselves a simple question.

**If we stopped doing this tomorrow, what would we expect to go wrong?**

# what did we expect to happen?

Suppose we introduced the weekly meeting because teams kept having to redo work when they discovered a dependency too late.

A few months later, everyone agrees that the meeting has been a lovely way to get to know people on other teams. We're also spending a considerable amount of time in it.

Having written down what we expected gives us a few questions to come back to.

- Which dependencies did we discover earlier than we otherwise would have?
- What work did that save us?
- Who needed to be there for that to happen?
- What else, good or bad, came out of meeting regularly?

We might happily keep meeting for the sake of getting to know each other. We might even decide to have lunch together instead. We'd still want to know whether teams are having to redo their work.

Writing down [[challenging our thinking|what we expect to happen]] before we know the outcome makes it easier to notice when we've changed our minds about what counts as success.

**A decision log can also be a record of how our understanding has changed.**

### Would we make the same decision again?

Suppose nobody had to redo any work in the three months after we introduced the meeting. We might be rather pleased with ourselves.

How many projects involved more than one team during those three months?

If the answer is none, we've learnt very little about how useful the meeting is. Suppose we find this in the log.

*“We have four projects involving several teams starting next month. Let's try meeting once a week for three months.”*

If all four projects were postponed a week later, I'd have a different question. *Did anyone think to cancel the meetings?*

In *Think Again*, Adam Grant suggests looking at how we reached a decision as well as how it turned out. One advantage of keeping a log is that we can try this even with decisions that worked out beautifully.

# how to do it

Keep the log somewhere the people affected can easily find it. Whoever owns the decision should make sure it's recorded while the reasoning is still fresh.

Start with **what was decided, who decided, when and why**. A few sentences are often enough. Use whichever of the extra prompts below will help someone understand or revisit this particular decision.

Make it easy to ask questions and contribute missing context. When a decision changes, keep the original entry and link it to the one that replaces it. That way people can see both what applies now and how we got here.

<section class="decision-template" aria-label="Decision log template">
  <div class="decision-title"><strong>Decision</strong> <em>[short, descriptive title]</em></div>
  <dl>
    <dt>What</dt><dd>What have we decided to do?</dd>
    <dt>Who decided</dt><dd>Who made the decision and who can answer questions about it?</dd>
    <dt>When</dt><dd>When was the decision made?</dd>
    <dt>Why</dt><dd>What are we trying to achieve, and why do we think this approach will help?</dd>
  </dl>
  <details open>
    <summary>Add where useful</summary>
    <dl>
    <dt>Context and constraints</dt><dd>What circumstances shaped the choice?</dd>
    <dt>Alternatives and trade-offs</dt><dd>What else did we consider? What are we giving up?</dd>
    <dt>Assumptions</dt><dd>What needs to be true for this decision to make sense?</dd>
    <dt>Expected outcome</dt><dd>What do we expect to change, and how might we notice?</dd>
    <dt>People consulted</dt><dd>Whose input informed the decision?</dd>
    <dt>People affected</dt><dd>Who needs to know, and who will tell them?</dd>
    <dt>Status</dt><dd>Proposed / decided / superseded.</dd>
    <dt>Revisit when</dt><dd>What date, event or change in circumstances should prompt a review?</dd>
    <dt>Actual outcome</dt><dd>What happened, and what did we learn?</dd>
    <dt>Related records</dt><dd>What informed this decision? Which decisions does it replace, or which one replaced it?</dd>
    </dl>
  </details>
</section>

### links and resources

> [!BOOK] Mike Monteiro - Design Is a Job (second edition)
> See “Presenting Work” for his advice on explaining design choices through the goals they serve.

# footer
quote sources:
simon sinek