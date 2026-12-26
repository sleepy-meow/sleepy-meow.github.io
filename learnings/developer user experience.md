> Your company should be your best product, since it’s the product that produces all the others. (Jason Fried, Signal v. Noise)

Most of us understand the value of UX in the products we build. An often overlooked opportunity is to apply that same knowledge to the systems through which we build them: our tools, processes, and ways of working.
# the accumulating cost of friction

When a project evolves, things get more complex, more people join, and iteration time slowly creeps up. It's easy to miss when you're just focused on making stuff, and to think _"we ain't got no time to look at all the time we're wasting"_.

But even seemingly minor inefficiencies add up, a lot. One person wasting 10 minutes each day doesn't sound like much. Across 50 people, however, that adds up to roughly the equivalent of one person's entire annual working time.

And that's without accounting for the additional costs of interrupted focus, cognitive load, or frustration.

A common response to slow progress is to hire more people, which can introduce [[the hidden cost of complexity#lines of communication|additional coordination costs]], potentially amplifying the very friction that's slowing development down.

_Optimizing how work gets done allows us to increase development capacity without necessarily increasing the size or complexity of the organization._
# ways of working have a user experience

A tool, a meeting, a handoff, or a process can either make that work easier, or require people to remember unwritten rules, search for information, repeat themselves, and work around obstacles.

The same questions we ask about a user interface apply here: Is it clear what to do next? Can people find what they need? Do they know what happened after taking action? Can they recover from a mistake?

[Usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) give useful prompts for noticing this friction. A request that disappears without acknowledgment is a visibility problem. A workflow that depends on remembering instructions from a meeting places a burden on memory. A temporary process with no way to revisit it leaves people stuck.

| UX principle                   | Organizational equivalent                     |
| ------------------------------ | --------------------------------------------- |
| Visibility of system status    | Knowing what happened to a request            |
| Recognition rather than recall | Accessible decisions and instructions         |
| Error recovery                 | Being able to reverse a decision              |
| User control                   | Having discretion over how to solve a problem |
| Consistency                    | Predictable expectations across teams         |

# UX as an organizational capability

> The environment must be built by the people who live in it. (christopher alexander, the timeless way of building)

Organizations may already possess considerable expertise in how people process information, learn, make decisions, and interact with systems, without necessarily making use of it when designing their own working environments.

The opportunity is not just to improve individual tools or workflows, but to make UX knowledge part of how the organization identifies problems, evaluates trade-offs, and makes decisions about its own development.

This relates to the concept of [UX maturity](https://www.nngroup.com/articles/ux-maturity-model/): it's not just about the expertise an organization has, but its ability to consistently put that expertise to use.

Applying this in practice starts with understanding how work actually gets done, involving the people doing it, and evaluating improvements against their intended outcomes.

Related: [[understanding the problem]], [[start with the users]]

# designing for flow state

The goal isn't just to make work more efficient, but to create conditions in which people can become immersed in meaningful work.

> _“The flow state is an optimal state of intrinsic motivation, where the person is fully immersed in what they are doing.”_

**Conditions that support flow:**
- Clear goals and direction
- Timely feedback
- A balance between skills and challenge
- Autonomy over the approach
- Room for experimentation and failure
- Freedom from unnecessary distractions

Someone may enjoy solving difficult problems but spend much of their day waiting for approvals, navigating tools, switching contexts, or trying to establish what they're supposed to be solving.

From this perspective, motivation and creative performance are also developer user experience considerations.

## group flow

Flow can also emerge through collaboration, where ideas build on each other almost effortlessly, or a collaborative problem-solving session where people lose track of time and get somewhere none of them could have arrived individually.

Group flow isn't simply several people experiencing individual flow at the same time, but emerges through their interactions. Some of the conditions:

**Shared horizon**
a clear, team-level common goal, which is internalized by all members of the team

**Ownership**
ability to take meaningful responsibility for a piece of the whole 

**Autonomy**
the absence of coercion (move, adapt, improvise without needing permission)

**Constant communication**
when everyone is fully engaged and deep listening, when focused on the natural progress emerging from members’ work, not on meeting a deadline set by management.

**Equal participation**
when all participants play an equal role in the collective creation of the final performance.

Many of these conditions are also conditions for psychological safety and effective collaboration.

> [!LINK] Article · Troy Erstling: [The Neuroscience of Group Flow](https://troyerstling.com/group-flow/)


# the invisible work behind visible results

Documentation, onboarding, planning, knowledge sharing and research rarely produce immediately visible results. Instead, they improve our ability to produce results in the future.

When we consistently prioritize visible output over these activities, we accumulate organizational debt. People spend increasing amounts of time rediscovering information, navigating complexity, and fixing problems that could have been prevented.

If this work is something we only do when we have spare time, a sufficiently busy organization will never do it.

As friction accumulates, it consumes the very time and attention needed to address it, gradually reducing the organization's capacity to improve and adapt.

# the firefighting trap

When everyone's time is fully allocated, even small unexpected problems can create delays elsewhere in the organization.

As more time is spent firefighting, less time remains to address the underlying causes. Preventative work starts to look like a luxury, and successful prevention is often invisible: nobody notices problems that didn't happen.

Spare capacity allows people not only to respond to emerging problems, but to prevent them from happening again and improve how work is done.

*An organization can become less effective precisely because it's trying to use everyone's time as efficiently as possible.*

# a culture of busyness

> We are very good at being busy, on task, going to meetings, following process and protocol… but less good at asking: Should we be doing this at all?

Attention is a finite organizational resource. What we ask people to attend to determines what they have the capacity to notice, understand, and improve.

Creativity requires space to think. While being busy all the time can feel productive, it's hard to be truly present when the day is filled with back-to-back meetings.

When designing tools and ways of working, it's worth asking whether we're reducing the demands on the organization's collective attention or simply moving them from one person to another.

> [!LINK] Article · Megan Reitz: [Spaciousness](https://www.meganreitz.com/spaciousness)

An organization that allocates all of its capacity to executing its current plans leaves very little capacity for discovering how those plans could be improved.

> story
> Shower thoughts are a thing for a reason.
> 
> In hindsight, simply taking more breaks, going for a walk, looking out of the window for a while (or my personal favorite, taking a sauna where there is very little more to do than to let your thoughts wander), has almost always been a better use of time than staying glued to the computer screen for hours on end.
> 
> Yet it's surprisingly difficult to shake the deeply ingrained feeling that unless you're sitting at your computer typing away, you're not actually working.
# the cost of interrupted work
_Spending 50% on one project and 50% on another does not add up to 100%._

When allocating people's time across projects, it's easy to account for the hours without accounting for the cognitive cost of switching between them.

The distance between contexts matters as well. An artist interrupted by a technical problem needs to switch not only between tasks, but between different modes of thinking.

The way we allocate people's time affects how effectively they can use it.

![[context-switching.svg|528]]

> [!LINK] Article · Taskade: [Context switching - how to reduce it and achieve flow state](https://www.taskade.com/blog/reduce-context-switching)

Multitasking is mentally and physically stressful for everyone to the point that multitasking is used in laboratory experiments to study stressful environments. 

In addition, people may compensate for inefficient working conditions by increasing their effort, making the cost of those conditions invisible in conventional productivity measurements.
&&source: [the cost of interrupted work: more speed and stress ](https://www.researchgate.net/publication/221518077_The_cost_of_interrupted_work_More_speed_and_stress)


# designing for different kinds of minds

Just as there is no single user, there is no single developer.

Designing for neurodiversity is generally also just good UX. Providing different ways to access information, participate in discussions, and organize work can reduce unnecessary friction for everyone.

The goal is not necessarily to standardize how people work, but to make it easier for different people to do their best work.

> No single way of working, from where or when we work to how we communicate, is optimal for all of us. Implementing flexibility at the core of policies and practices can be a game changer for your teams’ efficiency.

> [!LINK] Article · Ubisoft: [Unlocking the power of neurodiversity in game development](https://news.ubisoft.com/en-us/article/4MdbqYqnJ4Mk2PGD5hjdYf/gdc-2023-unlocking-the-power-of-neurodiversity-in-game-development)

> [!LINK] Resources · Stephanie Walter: [Neurodiversity and UX: Essential Resources for Cognitive Accessibility](https://stephaniewalter.design/blog/neurodiversity-and-ux-essential-resources-for-cognitive-accessibility/)



%%
# processes != bureaucracy
A common misconception is that processes and bureaucracy are the same thing, but they are closer to opposites. A process is a decision made once so it doesn’t have to be made again. Bureaucracy is what remains when the steps outlive their purpose.

One way to tell them apart is to ask what problem each step solves, and whether steps whose purpose is no longer clear are still needed.
![[Pasted image 20261203185119.png|445]]

Processes also differ in what they do to autonomy. Some support it, set the goal and the boundaries, then get out of the way. Others dictate the steps and the approvals, moving judgment from the person doing the work to the person signing off. The first kind makes it easier for people to use their judgment. The second can gradually move judgment away from the people closest to the work.

Not all friction is unnecessary. Some processes exist to manage meaningful risks or coordinate decisions whose consequences extend beyond an individual team. The question is whether the friction is proportionate to the problem it solves.

Put simply, bureaucracy is just bad UX applied to processes.

%%




### links and resources

> [!BOOK] David Lightbown - [Designing the User Experience of Game Development Tools](https://uxofgametools.com/)
> The best book ever on this topic, very condensed and practical advice

> [!BOOK] Reid Hoffman - Masters of Scale
> The book, not the podcast

> [!LINK] Article · 52 Weeks of UX: [The process police](https://52weeksofux.com/post/531355908/the-process-police)

> [!LINK] Article · Nielsen Norman Group: [UX Crossfunctional Collaboration: Challenges and Strategies for Success](https://www.nngroup.com/articles/ux-collaboration-challenges/)

> [!LINK] Article · Nielsen Norman Group: [Communication Practices for Increasing UX Maturity](https://www.nngroup.com/articles/communication-practices/)


# footer
quote sources:
chris hayes - the sirens call
the venture mindset
