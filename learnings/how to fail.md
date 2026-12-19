> Failure isn't a necessary evil. In fact, it isn't evil at all. It is a necessary consequence of doing something new. (amy edmondson, the right kind of wrong: the science of failing well)

Finding a good idea often means trying things that don’t work. Sometimes those attempts help us refine an idea; sometimes they reveal something we weren’t looking for.

We might not even entirely know what we are looking for in advance, but stumble upon an invention through failing at something else.

# different kinds of failures

Before deciding how to respond to a failure, we need to understand what kind it was. In the book *The Right Kind of Wrong*, amy edmondson defines three categories of failures:

1. **Preventable:** deviation from a known good procedure in routine work. Never good news. Fix with training and system design.
2. **Complex:**  a novel confluence of factors in a familiar system, but not preventable in the conventional sense. Respond by analyzing the system, not the person.
3. **Intelligent:** an undesired result of a thoughtful step into new territory. Good news, as long as we learn from it. Edmondson's four criteria:
	- It's in new territory
	- it pursues a worthwhile opportunity
	- it's informed by what we already know (a hypothesis, not a gamble)
	- it's as small as possible while still teaching us something
%%
4. **Intelligent:**  Useful when it tests a worthwhile idea and gives us information we can act on
%%

## Framing the work as learning experiments

Rather than treating every decision as a commitment to a solution, we can often treat it as an experiment. We don't need to know in advance whether something will work, but we should know what we're hoping to learn.

The same iterative, user-centered approach we use to design products can be applied to how we work together.

It's basically _a continuous learning cycle_:
1. Understanding people's goals, context, and difficulties.
2. Forming a hypothesis about what might help.
3. Trying a small, preferably reversible change with the people affected.
4. Observing what happens, including unintended consequences.
5. Refining, keeping, or discarding the change based on what we learned.

Involving the people doing the work throughout the experiment, rather than just asking them to evaluate the result, makes it possible to draw on their understanding as the solution evolves.

The goal isn't to find the perfect way of working once, but to continually adapt it based on what we learn.
# Making it safer to experiment

> Trust doesn't mean that you trust that someone won't screw up—it means you trust them even when they do screw up.

Reducing avoidable failures can give us more room to try new things. When a small mistake is less likely to cause serious harm, we can spend less energy worrying about what might go wrong and more on exploring what might work.

One approach is to layer safeguards. The Swiss cheese model illustrates this: every layer has gaps, but another layer can catch what slips through. The layers reduce the chance that a mistake turns into a larger failure.

![[Pasted image 20260820092041.png|384]]

The aim is to provide enough protection for people to explore, without making experimentation unnecessarily difficult.

Failing well means being thoughtful about what we try, limiting the potential downside, and using what we learn to decide what to do next.

# learning from failures

A useful approach to learn from failures is to reconstruct the situation from the perspectives of the people involved, based on what they knew at the time.

Some useful questions:
- What did people know at different points in time?
- What made their decisions seem reasonable at the time?
- What assumptions were people working from?
- What information was missing or difficult to access?
- What conditions contributed to the outcome?
- What went well and prevented things from becoming worse?
- What could we change to make a better outcome more likely in the future?

The aim is not just to understand why something went wrong, but to understand how the system normally works, including the ways people adapt to its shortcomings.

**Making learning a regular practice**

We don't need to wait for something to go seriously wrong to learn from it. Near misses, everyday friction, unexpected successes and things that turned out differently than anticipated can all reveal something useful about the way we work.

**Closing the learning loop**

A retrospective that produces a list of action items isn't necessarily a successful retrospective. The value comes from what we learn, what changes as a result, and whether those changes actually help.

Making learnings accessible beyond the people who participated, helps avoid other teams have shit hit the fan separately.

**Blameless postmortems**
learning from incidents without making individuals the explanation for systemic failures.

**After-action reviews**
comparing what we expected to happen with what actually happened.

**Learning reviews**
exploring how work unfolds through the perspectives of those involved.

**Safety-II**
learning from how things go right, not just how they go wrong.

**Near-miss reporting**
learning from failures before they have significant consequences.

> [!QUOTE]- postmortem short
> # What happened  
> - Why did it happen (digging for the root cause) 
> - How did you fix it?  
> - Was it a permanent fix or a temporary one
> - How can we detect this earlier in the future if it happens again  
> - How can we prevent this from happening again
> - links and resources

> [!QUOTE]- postmortem template long
> **leadup**
> list sequence of events that led to the incident
> 
> **fault**
> describe how the change was implemented didn't work as expected. if possible, include relevant data visualizations
> 
>**impact**
>describe how internal and external users were impacted during the incident. include how many support cases were raised
>
>**detection**
>report when the team detected the incident and how they knew it was happening. describe how the team could've improved the time to detection
>
>**response**
>report who responded to the incident and describe what they did at what times. include any delays or obstacles to responding
>
>**recovery**
>report how the user impact was mitigated and when the incident was deemed resolved. describe how the team could've improved time to mitigation
>
>**timeline**
>detail the incident timeline (using utc) include lead-up events, post-impact event, and any decisions or changes made
>
>**five whys root cause identification**
>run a 5 whys analysis https://en.wikipedia.org/wiki/Five_whys to understand the true causes of the incident
>
>**blameless root cause**
>note the final root cause and describe what needs to change without placing blame to prevent this class of incident recurring
>
>**backlog check**
>review the engineering backlog to find out if there was unplanned work that could've prevented the incident or reduced its impact
>
>**related incidents**
>check if any past incidents could've had the same root cause. note what mitigation was attempted in those incidents and ask why this incident occurred again
>
>**lessons learned**
>describe what you learned, what went well, and how you can improve
>
>**follow-up tasks**
>list the jira issues created to prevent this class of incident in the future. note who is responsible, when they have to complete the work, and where that work is being tracked.

# identifying patterns over time
An individual incident may seem like an isolated event, but looking at several incidents together can help idenfify recurring patterns that aren't obvious when examining them separately.

### links & resources

> [!TIP] amy edmondson - the right kind of wrong: the science of failing well

> [!EXAMPLE] video: [It doesn’t matter if you fail. It matters *how* you fail](https://www.youtube.com/watch?v=Gb9tjnJWu5g)

> [!EXAMPLE] podcast: [how to succeed at failing ](https://freakonomics.com/podcast-tag/how-to-succeed-at-failing/)

> [!EXAMPLE] video: [Sidney Dekker: Learning from mistakes: No-blame management and accountable teams.](https://www.youtube.com/watch?v=5SsFOwtCYzY)

