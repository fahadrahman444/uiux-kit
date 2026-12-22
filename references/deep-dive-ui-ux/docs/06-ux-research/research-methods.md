# Research Methods

> **TL;DR** -- UX research methods fall into two broad categories: **qualitative** (understanding
> *why* users behave a certain way) and **quantitative** (measuring *what* they do and *how often*).
> Qualitative methods include user interviews, usability testing, diary studies, contextual inquiry,
> and focus groups. Quantitative methods include surveys, A/B testing, analytics, tree testing, and
> first-click testing. Raw research data becomes useful through **synthesis artifacts** -- personas,
> journey maps, empathy maps, affinity diagrams, and Jobs-to-be-Done frameworks. You measure the
> quality of user experience using **UX metrics** like the HEART framework, System Usability Scale,
> and Net Promoter Score. The right method depends on your **stage** (discovery, design, validation,
> or live product), your **budget**, and the **question** you are trying to answer. No single method
> tells the whole story -- triangulate across qualitative and quantitative data to build confidence
> in your decisions.

---

## Table of Contents

- [Why This Matters](#why-this-matters)
- [The Research Landscape](#the-research-landscape)
- [Qualitative Methods](#qualitative-methods)
  - [User Interviews](#user-interviews)
  - [Usability Testing](#usability-testing)
  - [Diary Studies](#diary-studies)
  - [Contextual Inquiry](#contextual-inquiry)
  - [Focus Groups](#focus-groups)
- [Quantitative Methods](#quantitative-methods)
  - [Surveys](#surveys)
  - [A/B Testing](#ab-testing)
  - [Analytics](#analytics)
  - [Tree Testing](#tree-testing)
  - [First-Click Testing](#first-click-testing)
- [Synthesis and Artifacts](#synthesis-and-artifacts)
  - [Personas](#personas)
  - [Journey Maps](#journey-maps)
  - [Empathy Maps](#empathy-maps)
  - [Affinity Diagrams](#affinity-diagrams)
  - [Jobs-to-be-Done Framework](#jobs-to-be-done-framework)
- [UX Metrics](#ux-metrics)
  - [HEART Framework](#heart-framework)
  - [Task-Level Metrics](#task-level-metrics)
  - [System Usability Scale](#system-usability-scale)
  - [Net Promoter Score](#net-promoter-score)
  - [Custom Metric Frameworks](#custom-metric-frameworks)
- [When to Use What](#when-to-use-what)
- [Key Takeaways](#key-takeaways)
- [References](#references)

---

## Why This Matters

> **Why This Matters** -- Every product decision carries risk. Will users understand this new
> navigation? Will this checkout flow convert? Is this feature solving a real problem or a
> hypothetical one? Research is how you reduce that risk systematically. Teams that skip
> research tend to build features nobody asked for, redesign interfaces that were not broken,
> and discover usability problems only after launch -- when fixing them is 10x more expensive.
> According to IBM's Systems Science Institute, fixing a defect found during the design phase
> costs 1x, while fixing the same defect after release costs 100x. UX research is not a luxury
> for teams with dedicated researchers -- it is a survival skill for any team shipping software.

```mermaid
flowchart LR
    A["Assumption"] --> B["Research"]
    B --> C["Evidence"]
    C --> D["Confident<br/>Decision"]
    D --> E["Better<br/>Outcome"]

    F["Assumption"] --> G["Skip Research"]
    G --> H["Opinion-Based<br/>Decision"]
    H --> I["Rework<br/>& Waste"]

    style A fill:#e74c3c,stroke:#333,color:#fff
    style B fill:#f39c12,stroke:#333,color:#fff
    style C fill:#2ecc71,stroke:#333,color:#fff
    style D fill:#2ecc71,stroke:#333,color:#fff
    style E fill:#27ae60,stroke:#333,color:#fff

    style F fill:#e74c3c,stroke:#333,color:#fff
    style G fill:#e74c3c,stroke:#333,color:#fff
    style H fill:#e74c3c,stroke:#333,color:#fff
    style I fill:#c0392b,stroke:#333,color:#fff
```

---

## The Research Landscape

Before diving into individual methods, it helps to understand how they relate to each other.
Research methods vary along two key dimensions:

1. **Qualitative vs. Quantitative** -- Do you need to understand motivations and mental
   models (qualitative) or measure behavior at scale (quantitative)?
2. **Attitudinal vs. Behavioral** -- Do you care about what people *say* they do (attitudinal)
   or what they *actually* do (behavioral)?

```mermaid
quadrantChart
    title Research Methods Landscape
    x-axis Behavioral --> Attitudinal
    y-axis Quantitative --> Qualitative
    quadrant-1 Qualitative + Attitudinal
    quadrant-2 Qualitative + Behavioral
    quadrant-3 Quantitative + Behavioral
    quadrant-4 Quantitative + Attitudinal
    User Interviews: [0.85, 0.85]
    Focus Groups: [0.80, 0.75]
    Diary Studies: [0.35, 0.80]
    Usability Testing: [0.25, 0.85]
    Contextual Inquiry: [0.20, 0.90]
    Surveys: [0.80, 0.20]
    A/B Testing: [0.15, 0.10]
    Analytics: [0.10, 0.15]
    Card Sorting: [0.40, 0.65]
    Tree Testing: [0.30, 0.30]
```

| Dimension | What It Tells You | Example Methods |
|-----------|-------------------|-----------------|
| Qualitative + Behavioral | What people *do* in rich detail | Usability testing, contextual inquiry, field studies |
| Qualitative + Attitudinal | What people *think and feel* | User interviews, diary studies, focus groups |
| Quantitative + Behavioral | What people *do* at scale | A/B testing, analytics, click tracking, tree testing |
| Quantitative + Attitudinal | What people *say* at scale | Surveys, NPS, SUS, desirability studies |

---

## Qualitative Methods

Qualitative methods generate rich, detailed data about user motivations, mental models, pain
points, and workflows. They answer "why" and "how" questions. Sample sizes are small (typically
5-30 participants), and analysis involves identifying themes and patterns rather than computing
statistics.

### User Interviews

User interviews are one-on-one conversations designed to understand a person's experiences,
needs, frustrations, and goals. They are the workhorse of qualitative research and often the
first method teams reach for during discovery.

#### Interview Types

```mermaid
flowchart TD
    INT["User Interview<br/>Types"]
    style INT fill:#f39c12,stroke:#333,color:#fff,font-weight:bold

    S["Structured"]
    SS["Semi-Structured"]
    U["Unstructured"]
    CI["Contextual<br/>Inquiry"]
    style S fill:#f5a962,stroke:#333,color:#fff
    style SS fill:#f5a962,stroke:#333,color:#fff
    style U fill:#f5a962,stroke:#333,color:#fff
    style CI fill:#f5a962,stroke:#333,color:#fff

    INT --> S
    INT --> SS
    INT --> U
    INT --> CI

    S --> SD["Fixed questions<br/>in fixed order"]
    SS --> SSD["Prepared questions<br/>with flexibility to explore"]
    U --> UD["Conversational<br/>open-ended dialogue"]
    CI --> CID["Interview conducted<br/>in user's environment"]
```

| Type | Structure | Best For | Risk |
|------|-----------|----------|------|
| **Structured** | Fixed questions, fixed order | Comparing responses across many participants; regulatory contexts | May miss unexpected insights because you cannot follow threads |
| **Semi-Structured** | Prepared guide with flexibility to probe | Most UX research contexts; balances consistency with depth | Requires skilled moderator to stay on track while exploring |
| **Unstructured** | Loose topic areas, conversational | Early exploration when you do not know what you do not know | Can wander off-topic; hard to compare across participants |
| **Contextual Inquiry** | Interview in the user's environment | Understanding real workflows, workarounds, and environment factors | Scheduling and logistics can be difficult; observer effect |

**Semi-structured interviews are the default choice for most UX research.** They provide
enough structure to ensure you cover your key topics while leaving room to follow unexpected
but valuable threads.

#### Avoiding Leading Questions

Leading questions are the single most common mistake in user interviews. A leading question
suggests the "right" answer and contaminates your data.

| Leading (Avoid) | Neutral (Use Instead) |
|------------------|-----------------------|
| "Don't you think the new design is easier?" | "How would you compare the old and new designs?" |
| "How much did you love the onboarding?" | "Walk me through your experience with onboarding." |
| "Was the checkout confusing?" | "Describe what happened when you tried to complete your purchase." |
| "Would you use this feature if we built it?" | "Tell me about the last time you encountered this problem." |
| "Most people prefer option A. Which do you prefer?" | "Looking at these options, what are your initial thoughts?" |

**The golden rule:** Ask about *past behavior* and *specific experiences*, not hypothetical
futures or general preferences. "Tell me about the last time you..." is almost always better
than "Would you ever...?"

#### The Jobs-to-be-Done Interview Framework

The JTBD interview framework, popularized by Bob Moesta and Chris Spiek, focuses on
understanding the *progress* a person is trying to make in a specific circumstance. Instead of
asking about features or products, you ask about the forces that led someone to adopt (or
abandon) a solution.

```mermaid
flowchart LR
    subgraph Push ["Push Forces"]
        P1["Problems with<br/>current solution"]
    end
    subgraph Pull ["Pull Forces"]
        P2["Appeal of<br/>new solution"]
    end
    subgraph Anxiety ["Opposing Forces"]
        A1["Anxiety about<br/>the new"]
        A2["Habit of<br/>the current"]
    end

    P1 --> Switch["Switching<br/>Moment"]
    P2 --> Switch
    A1 -.->|"Resists"| Switch
    A2 -.->|"Resists"| Switch

    style Push fill:#e74c3c,stroke:#333,color:#fff
    style Pull fill:#2ecc71,stroke:#333,color:#fff
    style Anxiety fill:#95a5a6,stroke:#333,color:#fff
    style Switch fill:#f39c12,stroke:#333,color:#fff
    style P1 fill:#e74c3c,stroke:#333,color:#fff
    style P2 fill:#2ecc71,stroke:#333,color:#fff
    style A1 fill:#95a5a6,stroke:#333,color:#fff
    style A2 fill:#95a5a6,stroke:#333,color:#fff
```

**Sample JTBD interview questions:**

1. "Take me back to when you first started looking for a solution. What was going on?"
2. "What was the trigger that made you say 'I need to do something about this'?"
3. "What other solutions did you consider? Why did you rule them out?"
4. "What concerns did you have before switching? What almost stopped you?"
5. "What did you expect to happen after the switch? How did reality compare?"
6. "If you could not use [product] anymore, what would you do instead?"

#### Sample General Interview Questions

These are adaptable starting points for semi-structured interviews:

- "Walk me through a typical day when you encounter [problem domain]."
- "What is the hardest part of [task] for you right now?"
- "Tell me about the last time [task] went wrong. What happened?"
- "What tools or workarounds are you currently using?"
- "If you had a magic wand, what would you change about how you [task]?"
- "Who else is involved when you [task]? How do you collaborate?"
- "How do you decide when [task] is done or successful?"

#### Practical Tips for Conducting Interviews

- **Record with consent.** Always ask permission. Use Zoom, Otter.ai, or a dedicated recorder.
- **Take notes *and* record.** Notes capture your in-the-moment impressions; recordings let
  you verify quotes and catch things you missed.
- **Debrief immediately.** Write up key insights within 30 minutes of the interview while your
  memory is fresh.
- **Plan for 45-60 minutes.** Shorter interviews feel rushed; longer ones fatigue participants.
- **Recruit 5-8 participants** per segment for most generative research studies.

---

### Usability Testing

Usability testing observes real users attempting to complete real tasks with your product (or
prototype). It is the single most valuable method for finding and fixing usability problems.

#### Moderated vs. Unmoderated

```mermaid
flowchart TD
    UT["Usability Testing"]
    style UT fill:#f39c12,stroke:#333,color:#fff,font-weight:bold

    M["Moderated"]
    UM["Unmoderated"]
    style M fill:#f5a962,stroke:#333,color:#fff
    style UM fill:#f5a962,stroke:#333,color:#fff

    UT --> M
    UT --> UM

    M --> M1["A facilitator guides<br/>the session in real time"]
    M --> M2["Can probe deeper<br/>on unexpected behavior"]
    M --> M3["Best for complex<br/>workflows and early prototypes"]

    UM --> UM1["Participant completes<br/>tasks independently"]
    UM --> UM2["Scales to more<br/>participants easily"]
    UM --> UM3["Best for simple tasks<br/>and benchmarking"]
```

| Dimension | Moderated | Unmoderated |
|-----------|-----------|-------------|
| **Facilitator present?** | Yes, guides and probes | No, scripted instructions only |
| **Depth of insight** | High -- can ask follow-up questions | Moderate -- limited to observable behavior |
| **Scale** | Typically 5-10 participants | Can run 50-100+ participants |
| **Cost per participant** | Higher (facilitator time) | Lower (automated) |
| **Setup effort** | Medium (script + scheduling) | Higher upfront (detailed task scripts) |
| **Best for** | Complex flows, early prototypes, exploratory | Simple tasks, benchmarking, A/B comparisons |

#### Remote vs. In-Person

| Dimension | Remote | In-Person |
|-----------|--------|-----------|
| **Geographic reach** | Global participant pool | Limited to local area |
| **Environment** | Participant's natural setting | Lab environment (controlled) |
| **Body language** | Limited (face only via video) | Full observation |
| **Cost** | Lower (no travel, no lab) | Higher (lab rental, travel) |
| **Tools** | Zoom, UserTesting, Maze, Lookback | Observation room, eye-tracking hardware |

#### Think-Aloud Protocol

The think-aloud protocol asks participants to verbalize their thoughts while completing tasks.
There are two variants:

- **Concurrent think-aloud:** The participant narrates their thinking *during* the task. Pros:
  captures in-the-moment thought processes. Cons: can alter behavior and slow task completion.
- **Retrospective think-aloud:** The participant completes the task silently, then reviews a
  recording and explains their thought process. Pros: does not alter behavior. Cons: relies on
  memory; participants may rationalize rather than recall.

**Prompts to keep participants talking:**

- "What are you thinking right now?"
- "What are you looking for?"
- "What do you expect will happen if you click that?"
- "I noticed you paused there. What was going through your mind?"

#### The Five-User Rule

Jakob Nielsen's research at Nielsen Norman Group demonstrated that **testing with 5 users
uncovers approximately 85% of usability problems** in an interface. The formula is:

```
N(1 - (1-L)^n)
```

Where `N` is the total number of problems, `L` is the proportion found per user (typically
~31%), and `n` is the number of users. The curve of diminishing returns is steep: going from
5 to 15 users increases problem discovery from 85% to 100%, but triples your cost.

```mermaid
xychart-beta
    title "Usability Problems Found vs. Number of Test Users"
    x-axis "Number of Users" [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
    y-axis "% Problems Found" 0 --> 100
    line [31, 52, 67, 78, 85, 90, 93, 95, 97, 98, 98.5, 99, 99.3, 99.5, 99.8]
```

**Implication:** Run **multiple rounds of 5 users** rather than one round of 15. After each
round, fix the problems you found, then test again to find the next layer.

#### Task-Based Testing

Every usability test should center on **realistic tasks** -- not "click on the Settings icon"
but "change your notification preferences so you only receive weekly email digests."

Good task design:

- **Scenario-based:** Provide context. "Imagine you just received a notification about a price
  drop on an item you were watching."
- **Goal-oriented:** State the desired outcome, not the steps. "Find out how to return an item
  you purchased last week."
- **Neutral language:** Do not use the same words that appear in the interface. If the button
  says "Returns," the task should say "send back an item."

#### Usability Testing Tools

| Tool | Type | Key Feature | Pricing Model |
|------|------|-------------|---------------|
| **UserTesting** | Moderated + Unmoderated | Large participant panel, video recordings | Per-session or subscription |
| **Maze** | Unmoderated | Integrates with Figma prototypes, quantitative metrics | Free tier + paid |
| **Lookback** | Moderated + Unmoderated | Live observation rooms, timestamped notes | Subscription |
| **UsabilityHub (Lyssna)** | Unmoderated | Quick tests (first-click, preference, 5-second) | Free tier + paid |
| **Hotjar** | Behavioral | Session recordings, heatmaps (live product) | Free tier + paid |

---

### Diary Studies

Diary studies ask participants to self-report their experiences over time -- typically days,
weeks, or even months. They capture behaviors, emotions, and contexts that cannot be observed
in a single lab session.

#### When to Use Diary Studies

- When the behavior you are studying happens **sporadically** (e.g., error recovery, onboarding
  moments, purchasing decisions)
- When **context matters** -- you need to understand where, when, and with whom the user
  interacts with your product
- When you want to understand **long-term adoption patterns**, habit formation, or abandonment
- When you are designing for **routines or workflows** that unfold over days or weeks

#### How to Structure a Diary Study

```mermaid
flowchart LR
    A["1. Define<br/>Research Questions"] --> B["2. Recruit<br/>Participants"]
    B --> C["3. Briefing &<br/>Onboarding"]
    C --> D["4. Collection<br/>Period"]
    D --> E["5. Follow-Up<br/>Interview"]
    E --> F["6. Analysis &<br/>Synthesis"]

    style A fill:#f39c12,stroke:#333,color:#fff
    style B fill:#f5a962,stroke:#333,color:#fff
    style C fill:#f5a962,stroke:#333,color:#fff
    style D fill:#f5a962,stroke:#333,color:#fff
    style E fill:#f5a962,stroke:#333,color:#fff
    style F fill:#f39c12,stroke:#333,color:#fff
```

1. **Define research questions.** What longitudinal behavior are you trying to understand?
2. **Recruit 10-15 participants.** Expect some dropout; over-recruit by 20-30%.
3. **Brief participants.** Explain what to report, how often, and in what format. Provide
   examples of good entries.
4. **Collect for 1-4 weeks.** Use structured prompts (time-based or event-based triggers).
5. **Conduct follow-up interviews.** Debrief each participant to clarify ambiguous entries and
   explore patterns.
6. **Analyze.** Look for recurring themes, turning points, and contextual triggers.

#### Tools for Diary Studies

- **dscout** -- Mobile diary study platform with video and photo entries
- **Indeemo** -- In-the-moment video capture with research management
- **Google Forms / Typeform** -- Budget-friendly alternative for text-based diaries
- **WhatsApp / Slack** -- Low-friction channels for brief daily check-ins (informal studies)

---

### Contextual Inquiry

Contextual inquiry is a field research method where you observe and interview users in their
actual work or life environment. It follows the **master-apprentice model**: the user is the
master (expert in their workflow), and the researcher is the apprentice (seeking to understand).

#### The Four Principles of Contextual Inquiry

| Principle | Description |
|-----------|-------------|
| **Context** | Go to the user's workplace or environment. Do not bring them to your lab. |
| **Partnership** | Collaborate with the user to understand their work. You are not just watching -- you are having an ongoing dialogue. |
| **Interpretation** | Share your interpretations with the user during the session. "It seems like you check email before every meeting. Is that right?" |
| **Focus** | Come with a clear focus for the observation, but be prepared to follow unexpected threads. |

#### When Contextual Inquiry Shines

- Enterprise software where workflows involve multiple tools, physical artifacts, and
  collaboration
- Healthcare, manufacturing, or logistics where the environment itself shapes behavior
- When you suspect users have developed **workarounds** that they do not think to mention in
  interviews (because the workaround feels "normal" to them)
- When you need to understand **interruptions, multitasking, and real-world conditions**

#### Practical Considerations

- Sessions typically last 2-3 hours
- Always get informed consent and any necessary workplace permissions
- Bring a note-taker so the lead researcher can focus on the conversation
- Photograph the environment (with permission) -- whiteboards, sticky notes, printouts, and
  dual-monitor setups are rich data

---

### Focus Groups

Focus groups gather 6-10 participants for a facilitated group discussion about a topic, concept,
or design. They generate a wide range of opinions quickly and can reveal how people talk about
your domain in their own language.

#### When Focus Groups Are Useful vs. Misleading

| Useful For | Misleading For |
|------------|----------------|
| Exploring vocabulary and mental models early in a project | Evaluating usability (group dynamics distort individual behavior) |
| Generating a broad range of reactions to a concept | Predicting whether individuals will actually use a product |
| Understanding social and cultural context around a behavior | Getting honest feedback on sensitive topics (social desirability bias) |
| Testing messaging, branding, and positioning | Replacing usability testing or interviews for design decisions |

**The fundamental risk of focus groups** is **groupthink**: dominant participants influence
others, and people self-censor to conform. This makes focus groups better for exploration than
evaluation.

#### How to Moderate a Focus Group

1. **Set ground rules.** "There are no wrong answers. We want to hear all perspectives."
2. **Use a discussion guide** with 8-12 questions, ordered from broad to specific.
3. **Manage dominant participants.** "Thank you, [name]. I want to make sure we hear from
   everyone. [Quieter person], what is your take?"
4. **Use activities** (card sorting, dot voting, ranking exercises) to break up pure discussion
   and generate more structured data.
5. **Record and have a note-taker.** The moderator cannot facilitate and take detailed notes
   simultaneously.

---

## Quantitative Methods

Quantitative methods generate numerical data that can be analyzed statistically. They answer
"how many," "how much," and "which one is better" questions. Sample sizes are larger (typically
dozens to thousands), and results can be generalized to a broader population when sampling is
done carefully.

### Surveys

Surveys collect self-reported data from a large number of respondents. They are the most
scalable attitudinal research method and can be deployed at any stage of the product lifecycle.

#### Survey Question Design

Good survey questions are clear, unbiased, and answerable. Common question types:

```mermaid
flowchart TD
    SQ["Survey Question<br/>Types"]
    style SQ fill:#f39c12,stroke:#333,color:#fff,font-weight:bold

    CL["Closed-Ended"]
    OP["Open-Ended"]
    style CL fill:#f5a962,stroke:#333,color:#fff
    style OP fill:#f5a962,stroke:#333,color:#fff

    SQ --> CL
    SQ --> OP

    CL --> MC["Multiple Choice"]
    CL --> LK["Likert Scale"]
    CL --> RK["Ranking"]
    CL --> YN["Yes / No"]

    OP --> FR["Free Response"]
    OP --> CM["Comment Box"]
```

#### Likert Scales

Likert scales measure the strength of agreement with a statement. Best practices:

- Use **5-point or 7-point scales**. 5-point is standard; 7-point provides more granularity.
- **Label all points**, not just the endpoints. "Strongly Disagree / Disagree / Neutral / Agree
  / Strongly Agree."
- **Keep the scale consistent** throughout the survey. Do not switch between 5-point and
  7-point mid-survey.
- **Avoid double-barreled questions.** "The app is easy to use and visually appealing" measures
  two things at once.

#### Net Promoter Score (NPS) in Surveys

NPS asks: "On a scale of 0-10, how likely are you to recommend [product] to a friend or
colleague?" Respondents are classified as:

- **Promoters (9-10):** Loyal enthusiasts
- **Passives (7-8):** Satisfied but unenthusiastic
- **Detractors (0-6):** Unhappy, may churn

**NPS = % Promoters - % Detractors** (range: -100 to +100)

#### System Usability Scale (SUS) in Surveys

SUS is a 10-item questionnaire that produces a single score (0-100) representing perceived
usability. It was created by John Brooke in 1986 and has been validated across thousands of
studies. (See detailed coverage in the [UX Metrics](#system-usability-scale) section below.)

#### Sample Size Considerations

| Goal | Minimum Sample | Notes |
|------|---------------|-------|
| Exploratory trends | 30-50 | Enough to spot patterns, not for statistical claims |
| Confidence intervals (95%) | 100-400 | Depends on population size and desired margin of error |
| Subgroup comparisons | 100+ per subgroup | Each segment needs sufficient representation |
| NPS benchmarking | 200+ | Standard recommendation for reliable NPS scores |

**Sample size calculator rule of thumb:** For a population of 10,000+, you need ~385 responses
for a 95% confidence level with 5% margin of error.

---

### A/B Testing

A/B testing (also called split testing or controlled experimentation) randomly assigns users to
two or more variants and measures which performs better on a predefined metric. It is the gold
standard for causal inference in product design.

#### Hypothesis Formation

Every A/B test should start with a clear hypothesis:

> "We believe that [change] will result in [measurable outcome] because [rationale based on
> research or data]."

**Example:** "We believe that changing the CTA button from 'Submit' to 'Get My Free Report'
will increase form completion rate by at least 10% because our interview data suggests users
are uncertain about what happens after submission."

#### Key Concepts

```mermaid
flowchart TD
    AB["A/B Test<br/>Design"]
    style AB fill:#f39c12,stroke:#333,color:#fff,font-weight:bold

    H["Hypothesis"]
    SS["Sample Size<br/>Calculation"]
    MDE["Minimum<br/>Detectable Effect"]
    SIG["Statistical<br/>Significance"]
    DUR["Test Duration"]

    AB --> H
    AB --> SS
    AB --> MDE
    AB --> SIG
    AB --> DUR

    H --> H1["Clear, falsifiable<br/>prediction"]
    SS --> SS1["Power analysis:<br/>80% power standard"]
    MDE --> MDE1["Smallest meaningful<br/>difference to detect"]
    SIG --> SIG1["p < 0.05 threshold<br/>(95% confidence)"]
    DUR --> DUR1["Run for full<br/>business cycles"]

    style H fill:#f5a962,stroke:#333,color:#fff
    style SS fill:#f5a962,stroke:#333,color:#fff
    style MDE fill:#f5a962,stroke:#333,color:#fff
    style SIG fill:#f5a962,stroke:#333,color:#fff
    style DUR fill:#f5a962,stroke:#333,color:#fff
```

| Concept | Definition | Why It Matters |
|---------|------------|----------------|
| **Statistical significance** | The probability that the observed difference is not due to chance (typically p < 0.05) | Prevents you from acting on random noise |
| **Statistical power** | The probability of detecting a real effect if one exists (typically 80%) | Prevents false negatives -- concluding "no difference" when there is one |
| **Minimum detectable effect (MDE)** | The smallest improvement you care about detecting | Determines required sample size; smaller MDE = more participants needed |
| **Confidence interval** | Range within which the true effect likely falls | More informative than a single p-value |

#### Common A/B Testing Pitfalls

| Pitfall | Problem | Solution |
|---------|---------|----------|
| **Peeking** | Checking results before the test reaches required sample size inflates false positive rate | Set sample size upfront; use sequential testing methods if you must check early |
| **Post-hoc segmentation** | Slicing results by segments after the test to find "winners" | Pre-register your segments. If you test 20 segments, expect 1 false positive by chance. |
| **Multiple comparisons** | Testing many variants without adjusting significance threshold | Use Bonferroni correction or Benjamini-Hochberg procedure |
| **Novelty effect** | Users react to change itself, not the change's quality | Run tests long enough (2+ weeks) for novelty to wear off |
| **Selection bias** | Non-random assignment to variants | Use proper randomization at the user level, not session level |
| **Ignoring practical significance** | A result is statistically significant but the effect is too small to matter | Define your MDE before the test. A 0.1% conversion lift may be "real" but not worth the engineering cost. |

#### A/B Testing Tools

| Tool | Strengths | Best For |
|------|-----------|----------|
| **Optimizely** | Full-featured experimentation platform, visual editor | Marketing teams, content experiments |
| **LaunchDarkly** | Feature flags with built-in experimentation | Engineering-driven experiments, gradual rollouts |
| **Statsig** | Statsig warehouse-native experimentation, free tier | Data-savvy teams, product growth |
| **Google Optimize** (sunset, but legacy) | Free, integrated with Google Analytics | Budget-conscious teams (note: sunset in 2023) |
| **VWO** | Visual editor, heatmaps, session recordings | Conversion rate optimization |
| **Split.io** | Feature flags and experimentation | Engineering teams, microservice architectures |

---

### Analytics

Behavioral analytics track what users actually do in your product. Unlike surveys (what people
say) or interviews (what people remember), analytics capture unfiltered reality at scale.

#### Event Tracking

Event tracking is the foundation of product analytics. You define meaningful user actions
("events") and record when they occur, along with relevant properties.

```
// Pseudocode event tracking
track("Button Clicked", {
  button_name: "Add to Cart",
  page: "Product Detail",
  product_id: "SKU-12345",
  price: 29.99,
  source: "recommendation_widget"
});
```

**Best practices for event taxonomies:**

- Use a **naming convention** consistently: `Object Action` (e.g., "Cart Viewed," "Item Added,"
  "Checkout Started," "Order Completed")
- Track **properties** that provide context (page, source, variant)
- Maintain a **tracking plan** -- a shared document listing every event, its properties, and
  when/where it fires
- Avoid tracking everything. **Track decisions, not movements.** You rarely need "Mouse Moved"
  or "Page Scrolled" as events.

#### Funnel Analysis

Funnel analysis measures how users progress through a sequence of steps (e.g., landing page
-> signup -> activation -> purchase). At each step, some users drop off. Funnels show you
*where* users abandon and *how many*.

```mermaid
flowchart TD
    S1["Landing Page<br/>10,000 visitors"] --> S2["Sign Up Page<br/>3,000 (30%)"]
    S2 --> S3["Onboarding Complete<br/>1,200 (40%)"]
    S3 --> S4["First Key Action<br/>600 (50%)"]
    S4 --> S5["Paid Conversion<br/>120 (20%)"]

    style S1 fill:#2ecc71,stroke:#333,color:#fff
    style S2 fill:#f39c12,stroke:#333,color:#fff
    style S3 fill:#e67e22,stroke:#333,color:#fff
    style S4 fill:#e74c3c,stroke:#333,color:#fff
    style S5 fill:#c0392b,stroke:#333,color:#fff
```

#### Heatmaps and Session Recordings

- **Heatmaps** aggregate click, scroll, and mouse-movement data into visual overlays showing
  where attention concentrates. They reveal whether users are clicking non-clickable elements,
  ignoring important CTAs, or not scrolling past the fold.
- **Session recordings** replay individual user sessions so you can watch exactly what happened.
  They are invaluable for understanding *how* a user encountered a problem -- not just *that*
  they did.

**Privacy note:** Session recordings can capture sensitive information. Configure tools to mask
form inputs, personal data, and payment information.

#### Analytics Tools

| Tool | Focus | Key Feature |
|------|-------|-------------|
| **Amplitude** | Product analytics | Behavioral cohorts, retention analysis, collaboration |
| **Mixpanel** | Product analytics | Powerful funnels, real-time data, user profiles |
| **Hotjar** | Qualitative analytics | Heatmaps, session recordings, on-site surveys |
| **FullStory** | Digital experience analytics | Session replay, frustration signals (rage clicks, dead clicks) |
| **PostHog** | Open-source product analytics | Self-hosted option, feature flags, session recordings |
| **Google Analytics** | Web analytics | Traffic sources, page views, conversions (free) |
| **Heap** | Auto-capture analytics | Retroactive analysis -- captures everything, define events later |

---

### Tree Testing

Tree testing (also called reverse card sorting) validates the findability of items within your
information architecture. You present users with a text-only hierarchy (no visual design, no
navigation UI) and ask them to find specific items.

#### How Tree Testing Works

1. Create a text-based tree representing your site's hierarchy
2. Write task scenarios: "Where would you go to find your order history?"
3. Participants navigate the tree, clicking into categories and subcategories
4. Measure: **task success rate**, **directness** (found it without backtracking), and **time
   to complete**

#### Why Strip the UI

By removing visual design and navigation chrome, tree testing isolates the question: "Does the
underlying organization make sense?" If users cannot find items in a text tree, no amount of
visual polish will fix the problem.

**Tools:** Optimal Workshop (Treejack), UserZoom, UXtweak

---

### First-Click Testing

First-click testing measures where users click *first* when given a task on a page or screen.
Research by Bob Bailey (2006) found that if a user's first click is correct, they have an 87%
chance of completing the task successfully. If the first click is wrong, the success rate drops
to 46%.

#### How It Works

1. Show participants a screenshot or prototype of a page
2. Give them a task: "You want to change your email notification settings. Where would you
   click first?"
3. Record where each participant clicks
4. Analyze the click distribution to see if it clusters on the correct target

**This method is fast (5-10 minutes per participant), cheap, and surprisingly predictive.** It
is excellent for validating page layouts, navigation menus, and dashboard designs.

**Tools:** Optimal Workshop (Chalkmark), UsabilityHub (Lyssna), Maze

---

## Synthesis and Artifacts

Raw research data -- interview transcripts, usability test recordings, survey responses --
are not insights. They become insights only through **synthesis**: the process of organizing,
interpreting, and distilling data into patterns and implications. This section covers the key
artifacts that result from synthesis.

```mermaid
flowchart LR
    A["Raw Data<br/>(transcripts, recordings,<br/>survey responses)"] --> B["Synthesis<br/>(coding, clustering,<br/>pattern-finding)"]
    B --> C["Artifacts<br/>(personas, journey maps,<br/>empathy maps)"]
    C --> D["Design<br/>Decisions"]

    style A fill:#e74c3c,stroke:#333,color:#fff
    style B fill:#f39c12,stroke:#333,color:#fff
    style C fill:#2ecc71,stroke:#333,color:#fff
    style D fill:#3498db,stroke:#333,color:#fff
```

### Personas

A persona is a fictional but evidence-based archetype representing a segment of your users. It
consolidates research findings into a humanized reference point that teams can rally around when
making design decisions.

#### How to Create Evidence-Based Personas

1. **Conduct research first.** Personas without research are fiction, and fiction is dangerous
   because it feels authoritative.
2. **Identify behavioral patterns.** Cluster interview participants by their goals, pain points,
   workflows, and decision-making criteria -- not demographics.
3. **Define 3-5 personas.** More than 5 becomes unmanageable; fewer than 3 may oversimplify.
4. **Include:**
   - Name and photo (to humanize)
   - Role/context (not just job title -- their relationship to your product)
   - Goals (what they are trying to achieve)
   - Pain points (what frustrates them)
   - Behaviors (how they currently approach the problem)
   - Quotes (real quotes from research)
   - Key scenarios (situations where they interact with your product)

#### Persona Anti-Patterns

| Anti-Pattern | Problem |
|--------------|---------|
| **Fictional personas** (created in a workshop without research) | Reflect the team's assumptions, not user reality. They *reinforce* biases instead of challenging them. |
| **Demographic-only personas** ("Sarah, 32, lives in Brooklyn, likes yoga") | Demographics rarely predict behavior. Two 32-year-olds in Brooklyn can have completely different needs. |
| **Too many personas** | Decision paralysis. If every persona has different needs, you cannot prioritize. |
| **Personas as decoration** | Posters on the wall that nobody references when making actual decisions. |
| **Static personas** | Never updated as the product and user base evolve. |

#### Jobs-to-be-Done vs. Personas Debate

The JTBD community argues that personas anchor you to *people* when you should be anchoring to
*progress*. Their argument: the same person hires different products for different jobs depending
on circumstance. A persona describes *who*; a job describes *why*.

**The pragmatic answer:** Use both. Personas ground your team in empathy and remind you that
users are real people. JTBD sharpens your focus on the functional, emotional, and social
progress users are trying to make. They are complementary lenses, not competing frameworks.

---

### Journey Maps

A journey map is a visual representation of the process a user goes through to accomplish a
goal with your product or service. It tracks the user's actions, thoughts, and emotions across
touchpoints over time.

```mermaid
flowchart LR
    subgraph Journey ["Customer Journey Map"]
        direction TB
        S1["Awareness"]
        S2["Consideration"]
        S3["Decision"]
        S4["Onboarding"]
        S5["Usage"]
        S6["Advocacy"]
    end

    subgraph Elements ["Map Elements"]
        direction TB
        E1["Actions: What user does"]
        E2["Thoughts: What user thinks"]
        E3["Emotions: How user feels"]
        E4["Touchpoints: Where interaction happens"]
        E5["Pain Points: What causes friction"]
        E6["Opportunities: Where to improve"]
    end

    Journey --- Elements

    style S1 fill:#f5a962,stroke:#333,color:#fff
    style S2 fill:#f5a962,stroke:#333,color:#fff
    style S3 fill:#f5a962,stroke:#333,color:#fff
    style S4 fill:#f5a962,stroke:#333,color:#fff
    style S5 fill:#f5a962,stroke:#333,color:#fff
    style S6 fill:#f5a962,stroke:#333,color:#fff
    style E1 fill:#3498db,stroke:#333,color:#fff
    style E2 fill:#3498db,stroke:#333,color:#fff
    style E3 fill:#3498db,stroke:#333,color:#fff
    style E4 fill:#3498db,stroke:#333,color:#fff
    style E5 fill:#3498db,stroke:#333,color:#fff
    style E6 fill:#3498db,stroke:#333,color:#fff
```

#### Emotional Curve

The emotional curve plots the user's satisfaction or frustration at each stage. It visually
highlights moments of delight and pain:

```mermaid
xychart-beta
    title "Emotional Curve: E-Commerce Purchase Journey"
    x-axis ["Browse", "Find Item", "Read Reviews", "Add to Cart", "Enter Shipping", "Enter Payment", "Confirmation", "Wait for Delivery", "Unbox"]
    y-axis "Emotion" -3 --> 3
    line [1, 2, 1, 2, -1, -2, 1, -1, 3]
```

Peaks represent moments of delight (finding the perfect item, unboxing). Valleys represent
pain points (entering shipping info, payment anxiety, waiting). Your design efforts should
focus on **raising the valleys** (reducing friction at pain points) and **sustaining the peaks**
(reinforcing delight moments).

#### Journey Map vs. Service Blueprint

A **journey map** shows the experience from the user's perspective. A **service blueprint**
extends it to show the behind-the-scenes processes (frontstage, backstage, and support
processes) that deliver that experience. Use journey maps for design; use service blueprints
for operations and cross-team alignment.

---

### Empathy Maps

An empathy map is a simple four-quadrant canvas that captures what a user **Says**, **Thinks**,
**Does**, and **Feels**. It is used during synthesis to organize qualitative data around a
single user or persona.

```mermaid
quadrantChart
    title Empathy Map Quadrants
    x-axis Observable --> Internal
    y-axis Cognitive --> Emotional
    quadrant-1 Thinks
    quadrant-2 Says
    quadrant-3 Does
    quadrant-4 Feels
```

| Quadrant | What to Capture | Data Sources |
|----------|-----------------|-------------|
| **Says** | Direct quotes from interviews | Interview transcripts, survey open-ends |
| **Thinks** | Beliefs, concerns, and questions the user has but may not say aloud | Inferred from behavior, think-aloud protocols |
| **Does** | Observable actions, workarounds, and behaviors | Usability tests, analytics, contextual inquiry |
| **Feels** | Emotions -- frustration, anxiety, delight, confusion | Diary studies, interview tone, facial expressions |

#### How to Facilitate an Empathy Mapping Session

1. Print or project the four-quadrant canvas (or use a digital whiteboard like Miro/FigJam)
2. Review research data together as a team
3. Write observations on sticky notes and place them in the appropriate quadrant
4. Look for **contradictions** between quadrants (e.g., users *say* they want customization
   but *do* not use custom settings) -- these are the richest insights

---

### Affinity Diagrams

Affinity diagramming (also called the KJ method, after its creator Jiro Kawakita) is a
bottom-up synthesis technique for organizing large amounts of qualitative data into themes.

#### How to Build an Affinity Diagram

```mermaid
flowchart TD
    A["1. Write observations<br/>on individual sticky notes"] --> B["2. Spread all notes<br/>on a surface"]
    B --> C["3. Silently group<br/>related notes"]
    C --> D["4. Label each group<br/>with a theme"]
    D --> E["5. Organize themes<br/>into higher-order categories"]
    E --> F["6. Identify patterns<br/>and insights"]

    style A fill:#f39c12,stroke:#333,color:#fff
    style B fill:#f5a962,stroke:#333,color:#fff
    style C fill:#f5a962,stroke:#333,color:#fff
    style D fill:#f5a962,stroke:#333,color:#fff
    style E fill:#f5a962,stroke:#333,color:#fff
    style F fill:#f39c12,stroke:#333,color:#fff
```

**Key principle:** Grouping should be **bottom-up**. Do not start with categories and sort
notes into them. Start with individual observations and let the categories emerge. This
prevents your existing mental model from filtering out surprising findings.

#### Remote Collaboration Tools for Affinity Mapping

| Tool | Key Feature |
|------|-------------|
| **Miro** | Infinite canvas, voting, timer, templates |
| **FigJam** | Integrated with Figma, lightweight, good for design teams |
| **MURAL** | Enterprise-grade, strong facilitation features |
| **Notion** | Database-driven, good for structured clustering |

---

### Jobs-to-be-Done Framework

The Jobs-to-be-Done (JTBD) framework, developed by Clayton Christensen, Tony Ulwick, and Bob
Moesta, reframes product strategy around the *progress* users are trying to make in their lives,
rather than the features a product offers.

#### Three Types of Jobs

| Job Type | Definition | Example |
|----------|------------|---------|
| **Functional** | The practical task the user is trying to accomplish | "Help me file my taxes accurately and on time" |
| **Emotional** | How the user wants to feel (or avoid feeling) | "Make me feel confident that I have not made a mistake" |
| **Social** | How the user wants to be perceived by others | "Make me look competent to my accountant" |

#### Job Stories vs. User Stories

Traditional user stories follow the format: *"As a [persona], I want to [action], so that
[benefit]."* Job stories replace the persona with a situation:

| Format | Example |
|--------|---------|
| **User Story** | "As a busy parent, I want to set up autopay, so that I never miss a bill." |
| **Job Story** | "When a bill is due and I am too busy to manually pay, I want to set it to pay automatically, so that I avoid late fees without thinking about it." |

The job story format emphasizes **context** (when/where) and **motivation** (anxieties and
desired outcomes) rather than a persona label. This often produces more actionable design
requirements.

#### When to Use JTBD

- **Product strategy:** Identifying which jobs are underserved in the market
- **Feature prioritization:** Ranking features by how well they address the most important jobs
- **Competitive analysis:** Understanding that competition comes from any solution to the same
  job, not just direct product competitors ("milkshakes compete with bananas and boredom")
- **Innovation:** Finding new jobs that existing products do not address

---

## UX Metrics

> **Why This Matters** -- "What gets measured gets managed." UX metrics provide an objective,
> trackable way to evaluate user experience quality, track improvements over time, and
> communicate the value of design work to stakeholders who think in numbers.

### HEART Framework

The HEART framework, developed by Kerry Rodden and colleagues at Google, organizes UX metrics
into five categories. For each category, you define **Goals**, **Signals**, and **Metrics**
(GSM).

```mermaid
flowchart TD
    HEART["HEART<br/>Framework"]
    style HEART fill:#f39c12,stroke:#333,color:#fff,font-weight:bold

    H["Happiness"]
    E["Engagement"]
    A["Adoption"]
    R["Retention"]
    T["Task Success"]
    style H fill:#e74c3c,stroke:#333,color:#fff
    style E fill:#f39c12,stroke:#333,color:#fff
    style A fill:#2ecc71,stroke:#333,color:#fff
    style R fill:#3498db,stroke:#333,color:#fff
    style T fill:#9b59b6,stroke:#333,color:#fff

    HEART --> H
    HEART --> E
    HEART --> A
    HEART --> R
    HEART --> T

    H --> H1["Satisfaction, NPS,<br/>SUS scores"]
    E --> E1["Session frequency,<br/>feature usage depth"]
    A --> A1["New users, upgrades,<br/>feature activation"]
    R --> R1["Churn rate, renewal<br/>rate, DAU/MAU"]
    T --> T1["Success rate, time<br/>on task, error rate"]
```

| Category | What It Measures | Example Signals | Example Metrics |
|----------|-----------------|-----------------|-----------------|
| **Happiness** | User satisfaction and perceived quality | Survey responses, star ratings, NPS | SUS score, CSAT score, NPS |
| **Engagement** | Depth and frequency of interaction | Actions per session, return frequency | DAU/WAU ratio, avg. session duration |
| **Adoption** | New user acquisition and feature discovery | Account creation, feature first-use | % of users who complete onboarding, feature adoption rate |
| **Retention** | Users who continue using the product | Return visits, subscription renewals | D7/D30 retention, churn rate |
| **Task Success** | Ability to complete key tasks effectively | Task completion, errors, time on task | Task success rate, error rate, time to complete |

**You do not need to track all five categories.** Choose the 1-3 most relevant to your product
and current goals. For example, a new product might focus on Adoption and Task Success, while
a mature product might focus on Retention and Happiness.

---

### Task-Level Metrics

These metrics are collected during usability testing or from live product analytics:

| Metric | Definition | How to Measure | Benchmark |
|--------|------------|----------------|-----------|
| **Task success rate** | % of users who complete a task without errors | Binary (pass/fail) per user per task | >78% (Jeff Sauro's average across 1200 tasks) |
| **Time on task** | How long it takes to complete a task | Record start-to-completion time | Compare against your own baseline; there is no universal benchmark |
| **Error rate** | Number of errors committed during a task | Count wrong clicks, wrong selections, backtracking | Lower is better; track severity (recoverable vs. unrecoverable) |
| **Efficiency** | Task success relative to time or effort | Success rate / time on task | Compare across variants or over time |
| **Learnability** | Improvement across repeated attempts | Measure time on task across first, second, third use | Strong learnability = time drops 50%+ by third attempt |

---

### System Usability Scale

The System Usability Scale (SUS) is a 10-item questionnaire that yields a single score from
0 to 100 representing perceived usability. Created by John Brooke in 1986, it is the most
widely used standardized usability questionnaire, with over 1,300 published studies validating
its reliability.

#### The 10 SUS Items

| # | Statement | Response Scale |
|---|-----------|---------------|
| 1 | I think that I would like to use this system frequently | Strongly Disagree (1) to Strongly Agree (5) |
| 2 | I found the system unnecessarily complex | Strongly Disagree (1) to Strongly Agree (5) |
| 3 | I thought the system was easy to use | Strongly Disagree (1) to Strongly Agree (5) |
| 4 | I think that I would need the support of a technical person to use this system | Strongly Disagree (1) to Strongly Agree (5) |
| 5 | I found the various functions in this system were well integrated | Strongly Disagree (1) to Strongly Agree (5) |
| 6 | I thought there was too much inconsistency in this system | Strongly Disagree (1) to Strongly Agree (5) |
| 7 | I would imagine that most people would learn to use this system very quickly | Strongly Disagree (1) to Strongly Agree (5) |
| 8 | I found the system very cumbersome to use | Strongly Disagree (1) to Strongly Agree (5) |
| 9 | I felt very confident using the system | Strongly Disagree (1) to Strongly Agree (5) |
| 10 | I needed to learn a lot of things before I could get going with this system | Strongly Disagree (1) to Strongly Agree (5) |

#### How to Score SUS

1. For **odd-numbered items** (1, 3, 5, 7, 9): subtract 1 from the response value
2. For **even-numbered items** (2, 4, 6, 8, 10): subtract the response value from 5
3. Sum all 10 adjusted scores
4. Multiply by 2.5

This produces a score from 0 to 100. **Note:** This is NOT a percentage. A score of 68 does
not mean "68% usable."

#### Interpreting SUS Scores

| Score Range | Grade | Adjective | Interpretation |
|-------------|-------|-----------|----------------|
| 90-100 | A+ | Best Imaginable | Exceptional. Top 1% of products tested. |
| 80-89 | A | Excellent | Strong usability. Users rarely struggle. |
| 68-79 | B-C | Good to OK | Above average. Room for improvement. |
| 51-67 | D | Poor | Below average. Users encountering significant friction. |
| 0-50 | F | Awful | Critical usability problems. Redesign needed. |

**The average SUS score across all products studied is 68.** A score above 68 is above average;
below 68 is below average. (Source: Jeff Sauro, "A Practical Guide to the System Usability
Scale")

---

### Net Promoter Score

NPS measures customer loyalty through a single question: "How likely are you to recommend
[product] to a friend or colleague?" (0-10 scale).

**Calculation:** NPS = % Promoters (9-10) - % Detractors (0-6). Passives (7-8) are excluded.

#### NPS Benchmarks

| Score | Interpretation |
|-------|----------------|
| 70+ | World-class (Apple, USAA, Costco territory) |
| 50-69 | Excellent |
| 30-49 | Good |
| 0-29 | Room for improvement |
| Negative | More detractors than promoters; serious concern |

#### NPS Limitations

- **It is a lagging indicator.** By the time NPS drops, users are already unhappy.
- **It conflates many factors.** A low NPS might reflect pricing, customer support, product
  quality, or brand perception -- it does not tell you *what* to fix.
- **Cultural bias.** Users in some cultures systematically rate higher or lower.
- **Single-question fragility.** One question cannot capture the complexity of user experience.

**When NPS is useful:** Tracking trends over time, comparing against industry benchmarks, and
as a leading indicator of churn when combined with qualitative follow-up ("What is the primary
reason for your score?").

---

### Custom Metric Frameworks

#### North Star Metric

A North Star Metric is a single metric that best captures the core value your product delivers
to users. It aligns the entire company around one measurable outcome.

| Company | North Star Metric | Why |
|---------|-------------------|-----|
| Spotify | Time spent listening | Captures engagement and value delivery |
| Airbnb | Nights booked | Represents core transaction value |
| Facebook | Daily active users | Measures habitual engagement |
| Slack | Messages sent within teams | Represents collaboration (core value prop) |
| Figma | Weekly active editors | Measures active design collaboration |

#### Pirate Metrics (AARRR)

Dave McClure's Pirate Metrics framework breaks the user lifecycle into five stages:

```mermaid
flowchart LR
    A1["Acquisition<br/>How do users<br/>find you?"]
    A2["Activation<br/>Do they have a<br/>great first experience?"]
    R1["Retention<br/>Do they<br/>come back?"]
    R2["Revenue<br/>Do they<br/>pay?"]
    R3["Referral<br/>Do they tell<br/>others?"]

    A1 --> A2 --> R1 --> R2 --> R3

    style A1 fill:#e74c3c,stroke:#333,color:#fff
    style A2 fill:#e67e22,stroke:#333,color:#fff
    style R1 fill:#f39c12,stroke:#333,color:#fff
    style R2 fill:#2ecc71,stroke:#333,color:#fff
    style R3 fill:#3498db,stroke:#333,color:#fff
```

| Stage | Question | Example Metrics |
|-------|----------|-----------------|
| **Acquisition** | How do users discover you? | Website visits, app installs, signups by channel |
| **Activation** | Do they experience core value? | Onboarding completion, first key action |
| **Retention** | Do they return? | D1/D7/D30 retention, weekly active users |
| **Revenue** | Do they pay? | Conversion to paid, ARPU, LTV |
| **Referral** | Do they invite others? | Referral rate, viral coefficient, NPS |

---

## When to Use What

Choosing the right research method depends on three factors: the **question** you are trying to
answer, the **stage** of your product, and your **constraints** (time, budget, access to users).

### Decision Matrix by Product Stage

```mermaid
flowchart TD
    Q["What stage<br/>are you in?"]
    style Q fill:#f39c12,stroke:#333,color:#fff,font-weight:bold

    D["Discovery<br/>What should we build?"]
    DS["Design<br/>How should it work?"]
    V["Validation<br/>Does it work?"]
    L["Live Product<br/>How is it performing?"]

    Q --> D
    Q --> DS
    Q --> V
    Q --> L

    D --> D1["User Interviews"]
    D --> D2["Contextual Inquiry"]
    D --> D3["Diary Studies"]
    D --> D4["Surveys (exploratory)"]
    D --> D5["Competitive Analysis"]

    DS --> DS1["Card Sorting"]
    DS --> DS2["Tree Testing"]
    DS --> DS3["First-Click Testing"]
    DS --> DS4["Usability Testing (prototype)"]
    DS --> DS5["Empathy Maps & Journey Maps"]

    V --> V1["Usability Testing (high-fi)"]
    V --> V2["A/B Testing"]
    V --> V3["SUS Surveys"]
    V --> V4["Benchmark Tasks"]

    L --> L1["Analytics"]
    L --> L2["A/B Testing"]
    L --> L3["NPS / CSAT Surveys"]
    L --> L4["Session Recordings"]
    L --> L5["Heatmaps"]

    style D fill:#e74c3c,stroke:#333,color:#fff
    style DS fill:#e67e22,stroke:#333,color:#fff
    style V fill:#f39c12,stroke:#333,color:#fff
    style L fill:#2ecc71,stroke:#333,color:#fff
```

### Method Comparison Table

| Method | Time to Results | Cost | Participants | Expertise Needed | Question Type |
|--------|----------------|------|--------------|------------------|---------------|
| User Interviews | 1-2 weeks | Low-Medium | 5-8 per segment | Medium (interviewing) | Why do users behave this way? |
| Usability Testing | 1-2 weeks | Medium | 5 per round | Medium (facilitation) | Can users complete key tasks? |
| Diary Studies | 2-6 weeks | Medium | 10-15 | Medium-High | How does behavior change over time? |
| Contextual Inquiry | 1-3 weeks | High | 5-10 | High (field research) | What is the real-world context? |
| Focus Groups | 1-2 weeks | Medium | 6-10 per group | High (moderation) | What language and concepts resonate? |
| Surveys | Days-1 week | Low | 100-400+ | Medium (question design) | What do users think at scale? |
| A/B Testing | 1-4 weeks | Medium | 1,000+ per variant | High (statistics) | Which variant performs better? |
| Analytics | Ongoing | Low (tools) | All users | Medium (data literacy) | What are users doing? |
| Tree Testing | Days | Low | 50-100 | Low | Can users find things in the hierarchy? |
| First-Click Testing | Days | Low | 30-50 | Low | Do users click in the right place? |
| Card Sorting | 1-2 weeks | Low | 15-30 | Low | How do users categorize content? |

### Budget and Timeline Considerations

**If you have no budget and no time:**
- Run **5-second tests** using free tools (UsabilityHub/Lyssna free tier)
- Do **guerrilla usability testing** -- ask 3-5 people in a coffee shop to attempt a task
- Analyze **existing analytics data** you already collect
- Run an **internal heuristic evaluation** using Nielsen's 10 heuristics

**If you have a small budget ($1,000-5,000):**
- Run **5-8 moderated usability tests** via video call with a small incentive ($50-100 each)
- Deploy a **survey** using Typeform or Google Forms
- Run **tree testing or card sorting** via Optimal Workshop

**If you have a full research budget:**
- Build a **continuous research program** with regular interview cadences
- Run **A/B tests** with proper power analysis
- Conduct **diary studies** and **contextual inquiries** for deep understanding
- Invest in **analytics infrastructure** (Amplitude/Mixpanel + Hotjar/FullStory)

### Research Democratization

Research democratization means enabling non-researchers (designers, developers, PMs) to conduct
some research safely. This scales research capacity without requiring every study to go through
a dedicated researcher.

**What non-researchers can safely do:**

- Run moderated usability tests with a prepared script
- Deploy pre-built survey templates (NPS, SUS, CSAT)
- Conduct customer interviews with a prepared discussion guide
- Review analytics dashboards and session recordings
- Run card sorting and tree testing studies

**What should stay with trained researchers:**

- Study design and research question formulation
- Complex qualitative synthesis
- Statistical analysis of experiment results
- Sensitive or high-stakes research (healthcare, finance, vulnerable populations)
- Training and quality control for democratized research

**How to enable safe democratization:**

1. Create **templates** for common study types (interview guides, usability test scripts)
2. Build a **participant panel** so anyone can recruit without starting from scratch
3. Establish **quality checks** -- researchers review scripts before execution
4. Maintain a **research repository** (Dovetail, Notion, Airtable) so findings are findable
5. Run **training workshops** covering basics: avoiding leading questions, taking notes,
   reporting findings

---

## Key Takeaways

1. **Qualitative methods reveal *why*; quantitative methods measure *what*.** You need both.
   Qualitative research generates hypotheses; quantitative research tests them.

2. **Five users find 85% of usability problems.** Do not wait for a large sample. Test early,
   test often, test with small groups, and iterate between rounds.

3. **What people say and what people do are different things.** Surveys and interviews capture
   attitudes; analytics and usability testing capture behavior. Triangulate across both to get
   the full picture.

4. **Synthesis is where the value lives.** Raw data sitting in transcripts is waste. Turn it
   into personas, journey maps, and affinity diagrams that your team can use to make decisions.

5. **The HEART framework organizes UX metrics.** Happiness, Engagement, Adoption, Retention,
   and Task Success cover the full spectrum. Choose 1-3 categories based on your product stage.

6. **SUS is the most validated usability questionnaire.** The average score across all products
   is 68. Above 68 is above average; 80+ is strong.

7. **A/B testing requires discipline.** Define your hypothesis and sample size before you start.
   Do not peek at results early. Do not slice data after the fact to find winners.

8. **The right method depends on your question, stage, and constraints.** Use the decision
   matrix to choose. When in doubt, start with usability testing -- it has the highest insight-
   per-dollar ratio of any method.

9. **Research is a team sport.** Democratize research to scale capacity, but keep trained
   researchers involved in design, synthesis, and quality control.

10. **Bias is the enemy.** Leading questions, small samples, confirmation bias, and groupthink
    all distort findings. Build safeguards into your process: neutral question wording, diverse
    participant recruitment, and structured synthesis methods.

---

## References

### Books

- Portigal, S. (2013). *Interviewing Users: How to Uncover Compelling Insights*. Rosenfeld Media.
- Krug, S. (2014). *Don't Make Me Think, Revisited*. New Riders.
- Krug, S. (2010). *Rocket Surgery Made Easy*. New Riders.
- Christensen, C., Hall, T., Dillon, K., & Duncan, D. (2016). *Competing Against Luck*. Harper Business.
- Sauro, J. & Lewis, J. (2016). *Quantifying the User Experience*. Morgan Kaufmann.
- Sauro, J. (2011). *A Practical Guide to the System Usability Scale*. Measuring Usability LLC.
- Goodman, E., Kuniavsky, M., & Moed, A. (2012). *Observing the User Experience*. Morgan Kaufmann.

### Articles and Papers

- Nielsen, J. (2000). "Why You Only Need to Test with 5 Users." Nielsen Norman Group. [https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/)
- Nielsen, J. (2012). "Usability 101: Introduction to Usability." Nielsen Norman Group. [https://www.nngroup.com/articles/usability-101-introduction-to-usability/](https://www.nngroup.com/articles/usability-101-introduction-to-usability/)
- Rodden, K., Hutchinson, H., & Fu, X. (2010). "Measuring the User Experience on a Large Scale: User-Centered Metrics for Web Applications." *Proceedings of CHI 2010*. [https://research.google/pubs/pub36299/](https://research.google/pubs/pub36299/)
- Brooke, J. (1996). "SUS: A Quick and Dirty Usability Scale." *Usability Evaluation in Industry*. [https://digital.ahrq.gov/sites/default/files/docs/survey/systemusabilityscale%2528sus%2529_comp%255B1%255D.pdf](https://digital.ahrq.gov/sites/default/files/docs/survey/systemusabilityscale%2528sus%2529_comp%255B1%255D.pdf)
- Sauro, J. (2011). "Measuring Usability with the System Usability Scale." MeasuringU. [https://measuringu.com/sus/](https://measuringu.com/sus/)
- Bailey, B. (2006). "Getting the Right Design and the Design Right." *Human Factors International*. [https://www.userfocus.co.uk/articles/firstclick.html](https://www.userfocus.co.uk/articles/firstclick.html)
- Reichheld, F. (2003). "The One Number You Need to Grow." *Harvard Business Review*. [https://hbr.org/2003/12/the-one-number-you-need-to-grow](https://hbr.org/2003/12/the-one-number-you-need-to-grow)
- Gibbons, S. (2018). "Journey Mapping 101." Nielsen Norman Group. [https://www.nngroup.com/articles/journey-mapping-101/](https://www.nngroup.com/articles/journey-mapping-101/)
- Gibbons, S. (2018). "Empathy Mapping: The First Step in Design Thinking." Nielsen Norman Group. [https://www.nngroup.com/articles/empathy-mapping/](https://www.nngroup.com/articles/empathy-mapping/)
- Laubheimer, P. (2020). "Diary Studies: Understanding Long-Term User Behavior and Experiences." Nielsen Norman Group. [https://www.nngroup.com/articles/diary-studies/](https://www.nngroup.com/articles/diary-studies/)
- Harley, A. (2018). "UX Expert Reviews." Nielsen Norman Group. [https://www.nngroup.com/articles/ux-expert-reviews/](https://www.nngroup.com/articles/ux-expert-reviews/)
- McClure, D. (2007). "Startup Metrics for Pirates: AARRR!" [https://www.slideshare.net/dmc500hats/startup-metrics-for-pirates-long-version](https://www.slideshare.net/dmc500hats/startup-metrics-for-pirates-long-version)

### Tools Referenced

- [UserTesting](https://www.usertesting.com/) -- Moderated and unmoderated usability testing
- [Maze](https://maze.co/) -- Unmoderated testing with Figma integration
- [Lookback](https://lookback.io/) -- Moderated research sessions
- [Optimal Workshop](https://www.optimalworkshop.com/) -- Card sorting, tree testing, first-click testing
- [Amplitude](https://amplitude.com/) -- Product analytics
- [Mixpanel](https://mixpanel.com/) -- Product analytics
- [Hotjar](https://www.hotjar.com/) -- Heatmaps and session recordings
- [FullStory](https://www.fullstory.com/) -- Digital experience analytics
- [Optimizely](https://www.optimizely.com/) -- Experimentation platform
- [LaunchDarkly](https://launchdarkly.com/) -- Feature flags and experimentation
- [Statsig](https://statsig.com/) -- Experimentation and feature flags
- [dscout](https://dscout.com/) -- Diary study platform
- [Dovetail](https://dovetailapp.com/) -- Research repository
- [Miro](https://miro.com/) -- Collaborative whiteboarding
