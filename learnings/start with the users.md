> ?You’ve got to start with the customer experience and work back toward the technology - not the other way around. (Steve Jobs, some keynote)

_Bite-sized learnings from designing tools and workflows for game developers._

# understanding the users

> [!SUCCESS] Defining user experience
> User experience refers to how a user interacts with and operates a product, system, or service, including perceptions of utility, ease of use, and efficiency.
> ![[ux-pyramid.svg|354]]

> [!SUCCESS] the importance of watching users work
> _**what people say they do vs what they actually do is often quite different**_
> 
> metrics and focus groups don’t replace actually sitting down with the users watching them work.
> 
> it’s totally normal that during development of a tool we become blind to our own design in some way.
> 
> ![[Pasted image 20260827141517.png|464]]
> this is also totally normal, the reason to sit next to the user when they are testing the tool is to have the chance to ask them to explain why.
>
> Suppose we notice that almost every artist opens the export settings, spends a few seconds looking through them and closes the window without changing anything.
>
> It seems like an easy step to eliminate. Then one of the artists explains what they're looking for.
>
> “That's the only place I can see which folder my files are going to end up in.”

> [!SUCCESS] Dogfooding
> There's value in getting personally annoyed by annoying workflows.
> 
> Skipping this step leaves room for missing big fundamental problems in the design. There’s also often lots of stuff that people won’t mention / don’t realize could be easily fixed or automated entirely.
> 
> When replacing existing tools, using older tools provides a baseline for comparison.

> [!SUCCESS] digging for the root cause
> Initial feedback may represent symptoms rather than underlying causes.
> - 5 whys

# choosing what to invest in

> [!SUCCESS] Finding the right balance
> maintaining balance between user, developer, and stakeholder requirements.
> ![[ux-balance.svg|624]]

> [!SUCCESS]  estimating return on investment
> A rough estimate of the value of an improvement can help decide what's worth investing in.
> 
> **Potential benefits**
> Time saved per occurrence × number of users × frequency of use × expected useful lifespan
> 
> **vs. the total cost**
> Development time + future maintenance & support + time it takes to adopt & learn + opportunity cost of not working on something else.
> 
> **Example**
> 5 minutes saved × 4 times a day × 35 users
> 
> = 11.7 hours per day, or roughly *350 days per year*
> 
> Other benefits, such as reducing cognitive load, avoiding context switching, reducing errors and enabling faster creative iteration, are harder to quantify but can be equally or even more valuable.
> 
> These calculations often end up looking like this:
> 
>  ![[Pasted image 20260827141326.png|296]]
> **Caveat:** the purpose of these estimates is to support better decisions, not to create an illusion of precision. **Creative work and human cognition can't be reduced to a single number**, and optimizing for what's easily measurable can come at the expense of things that are harder to measure but ultimately more valuable.

> [!SUCCESS] prioritization
> sometimes need to choose to let some fires burn - it’s easy to get caught up with lots of small things and miss the one thing that really matters.

> [!SUCCESS] Features vs goals
> More features do not always make a better tool, adding more features can introduce disproportionate complexity
> 
> ![[feature-complexity.svg|360]]
> every additional feature needs to be developed & maintained, and istime away from other things

> [!SUCCESS] do one thing really well
> a simple tool is easier to maintain

# designing for human cognition

> [!SUCCESS] designing for cognitive load
> A good rule of thumb is to ask: does this change reduce the cognitive load for the group as a whole, in the long run?
> 
> When designing interfaces, a useful heuristic is to consider the different kinds of effort involved:
> - Cognitive: thinking, remembering, making decisions.
> - Visual: scanning, finding, interpreting information.
> - Physical: clicking, typing, navigating.
> 
> More interactions are not inherently negative if they reduce the mental effort required to accomplish something.

> [!SUCCESS] reducing distractions
> context switching - a considerable time can be lost each time you switch your attention from one topic to another before regaining full focus.
> 
> it’s often possible to still “feel” like you’re doing something useful, but in the end get nothing done.
> 
> severity depends on the type of distraction (and [contexts you’re switching between](https://ics.uci.edu/~gmark/chi08-mark.pdf)), for example making art → figuring out why a tool doesn’t work is quite high.

> [!SUCCESS] common reasons why users didn’t read the manual
> - not knowing know it exists
> - it doesn’t exist
> - it’s difficult to find / navigate to
> - it’s hard to understand
> - it contains a lot of irrelevant information to the user
> 
> > “if the user can’t find it, it doesn’t exist”

# designing through learning

> [!SUCCESS] iterative design
> Frequent, small iterations reduce the need for significant course corrections.
> 
> analyze the situation → design 1+ focused improvements → evaluate impact on user experience
> 
> the goal of one iteration is to learn something out of it.
>
> ![[iteration-size.svg|528]]
> 
> The typical steps of iterative design in user interfaces:
 >    1. Create an initial interface design
 >    2. Present the design to several test users
 >    3. Note any problems had by the test user
 >    4. Refine interface to account for/fix the problems
>     1. Repeat steps 2-4 until user interface problems are resolved

> [!SUCCESS] prototypes
> validating early without writing complex code or setting a new workflow into stone.
> 
> vibe coding can be great for building scrappy prototypes simply to answer the question "would this idea be useful?"

> [!SUCCESS] user testing
> Testing early and frequently reduces the likelihood of developing unused or irrelevant features.
>
> Suppose we give artists a button to export everything in one go. A week later, they're still exporting files one at a time.
>
> Before we make the button any bigger, it might be worth asking someone to walk us through their last export.
>
> “Yesterday one of the trees failed to export. The tool told me it had exported 47 out of 48 trees. Any idea which one I need to fix?”
>
> **What did the old way of doing things make possible that the new one makes difficult?**

> [!SUCCESS] “we’re evaluating the tool, not the user”
> ^ important to say out loud before user testing  
> users often blame themselves for not understanding how to use a tool.

> [!SUCCESS] user testing & analogy to code reviews
> Without review, user interfaces and documentation can become difficult to understand.
> 
> Reviewing ensures clarity for others.

> [!SUCCESS]  learning from mistakes
> postmortems, decision logs, etc. help identify repeating patterns over time.

# enabling ownership and autonomy

> [!SUCCESS] building ownership through participation
> We end up adopting inefficient workflows or forget to update them when they stop serving their purpose. In the land of tech art the technology side of things is often easy, it's getting everyone onboard to change the way they're used to working that's the real challenge.
>
> One approach would be to spend months behind the scenes developing a tool or planning a change, and then presenting it to the team as "here you have it, we're going to use this whether you want it or not".
> 
> The other approach, which has worked quite well for tech art improvements, is to present ideas as deliberately scrappy looking prototypes. Most of them will be discarded, but when you find something valuable to improve, people will tell you about it. 

> [!SUCCESS]  lowering the barrier to contribute
> the lower the barrier is to extend a tool, the more people can help improve & customize it

> [!SUCCESS] Enabling people to make informed decisions
> a guide that enables people to make informed decisions will often outlive any tool or complex process. a good guide can also complement and reduce the overall complexity needed.
> 
> a guide can also be about a generic topic that isn’t explained well enough elsewhere (like this page i guess)

# sometimes the best tool is no tool

A problem that initially looks like it needs a technical solution may turn out to be a problem with how information is shared, how responsibilities are divided, or how the work is organized.

Sometimes a conversation, a useful guide, or a small change to a workflow accomplishes more than a new piece of technology.

Every tool we introduce also becomes something that people need to learn, maintain, and work around when it doesn't quite fit their needs.

The goal isn't to build better tools for their own sake, but to make the work easier.

%%
> "the minute you encourage someone to use a piece of technology, you are inherently responsible for it" (reid hoffman, masters of scale)

%%
### Resources
> [!BOOK] Reid Hoffman - Masters of Scale

> [!BOOK] David Lightbown - Designing the User Experience of Game Development Tools
> A practical approach to observing how people work, understanding their goals, and testing improvements to their tools.

> [!LINK] Article · Nielsen Norman Group: [10 usability heuristics for user interface design](https://www.nngroup.com/articles/ten-usability-heuristics/)

> [!LINK] Guide · Growth.Design: [The psychology of design](https://growth.design/psychology)
