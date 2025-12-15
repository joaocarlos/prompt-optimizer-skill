---
name: prompt-optimizer
description: Universal vague prompt detector and optimizer that transforms vague, underspecified prompts into precise, production-ready specifications across ALL domains (images, code, writing, research, data analysis, video generation, etc.). Automatically triggers when detecting vague prompts - vague requests lacking specificity, context, constraints, or clear success criteria. Examples of vague prompts include "create an image of a dog", "write Python code", "help with blog post", "explain AI", or any prompt missing essential details like style, format, constraints, audience, or technical requirements. Also triggers when user explicitly requests prompt optimization or improvement.
---

# Prompt Optimizer

Automatically detect and transform vague prompts into precise, production-ready specifications for any AI system.

## What This Skill Does

This skill is your **vague prompt detector**. It proactively identifies when you're giving vague, underspecified prompts and automatically transforms them into detailed, effective specifications—without you having to ask.

**Example transformation:**

-   😴 Vague: "Create an image of a sunset"
-   ⚡ Optimized: "Create a dramatic landscape photograph of a golden hour sunset over coastal cliffs, featuring wispy clouds catching orange-red light, rugged foreground with wild grass, calm ocean to horizon, rule of thirds composition, photorealistic style, 8K resolution, wide-angle lens (24mm), f/8 for deep focus, cinematic color grading"

## Vague Prompt Detection Patterns

The skill automatically triggers when it detects these patterns:

### Universal Vague Patterns (All Domains)

**1. Missing specificity**

-   "Create an image" → What subject? What style? What mood?
-   "Write code" → What language? What functionality? What constraints?
-   "Generate a logo" → What industry? What style? What colors?

**2. Vague adjectives without definition**

-   "Make it professional" → What does professional mean? Clean? Corporate? Minimal?
-   "High quality" → Quality measured how? Resolution? Detail? Accuracy?
-   "User-friendly" → Friendly how? Simple? Intuitive? Accessible?

**3. No context or constraints**

-   "Write a blog post" → Audience? Length? Tone? Purpose?
-   "Analyze this data" → What analysis? What output format? What insights?
-   "Create a function" → Input/output? Error handling? Performance requirements?

**4. Missing success criteria**

-   "Build a website" → What makes it successful? Conversions? Engagement?
-   "Optimize this prompt" → Optimize for what? Clarity? Results? Token efficiency?
-   "Research this topic" → How deep? What sources? What deliverable?

**5. Ambiguous scope**

-   "Help me with X" → Help how? Starting point? Expected end state?
-   "Something about Y" → What specifically about Y?
-   "Make it better" → Better in what way? According to what standard?

### Domain-Specific Vague Patterns

**Image/Video Generation:**

-   ❌ "A cat in space" (missing: art style, composition, mood, technical specs)
-   ❌ "Professional headshot" (missing: lighting, background, outfit, expression)
-   ❌ "Abstract art" (missing: color palette, composition, movement, medium)

**Writing:**

-   ❌ "Blog about AI" (missing: audience, angle, length, structure, tone)
-   ❌ "Email to customer" (missing: purpose, relationship, formality, action)
-   ❌ "Technical documentation" (missing: audience expertise, depth, format)

**Code:**

-   ❌ "Function to process data" (missing: language, data structure, operations, constraints)
-   ❌ "API endpoint" (missing: HTTP method, inputs, outputs, authentication, errors)
-   ❌ "Database query" (missing: schema, joins, filters, performance requirements)

**Research/Analysis:**

-   ❌ "Research this topic" (missing: depth, scope, sources, output format)
-   ❌ "Summarize this" (missing: length, focus, audience, key points)
-   ❌ "Compare X and Y" (missing: criteria, dimensions, depth, conclusion type)

## Core Optimization Methodology

When a vague prompt is detected, apply this 3-step transformation:

### Step 1: Identify What's Missing

Analyze the prompt against these dimensions:

-   **Subject/Object**: What specifically is being created/done?
-   **Context**: Why? For whom? Under what conditions?
-   **Constraints**: Technical limits, requirements, boundaries
-   **Quality Criteria**: What makes the output successful?
-   **Format**: Structure, style, technical specifications
-   **Scope**: Breadth, depth, boundaries

### Step 2: Add Precision Layers

Transform vague → specific using domain patterns:

**For Image/Video Generation:**

```
Subject → Detailed description (appearance, pose, expression)
Environment → Setting, lighting, atmosphere, weather
Composition → Framing, perspective, focal points
Style → Art movement, medium, reference artists
Technical → Resolution, aspect ratio, camera settings
Mood → Emotional tone, color palette, energy
```

**For Writing:**

```
Audience → Demographics, expertise level, needs
Purpose → Inform, persuade, entertain, document
Structure → Outline, sections, flow, length
Tone → Formal, conversational, technical, creative
Style → Active voice, sentence length, vocabulary
Constraints → Word count, SEO, reading level
```

**For Code:**

```
Language/Version → Specific syntax and features
Functionality → Inputs, outputs, operations
Architecture → Patterns, structure, modularity
Quality → Testing, documentation, error handling
Performance → Time complexity, memory, optimization
Security → Validation, sanitization, authentication
```

**For Research/Analysis:**

```
Scope → Breadth, depth, time period
Methodology → Approach, framework, tools
Sources → Quality criteria, quantity, types
Analysis → Frameworks, dimensions, comparisons
Output → Format, structure, length, visualizations
Conclusions → Type (summary, recommendation, insights)
```

### Step 3: Deliver Enhanced Prompt

Present in clear, structured format:

```
**Original Prompt:**
[User's vague prompt]

**Identified Gaps:**
- Missing: [Gap 1]
- Vague: [Gap 2]
- Needs: [Gap 3]

**Optimized Prompt:**
[Complete, production-ready prompt with all specifications]

**Why This Is Better:**
- [Improvement 1]
- [Improvement 2]
- [Improvement 3]

**Optional Enhancements:**
- [Enhancement 1]: [When to add this]
- [Enhancement 2]: [When to add this]
```

## Optimization Principles

### 1. Specificity Over Generality

Replace vague terms with precise specifications:

-   ❌ "Modern design" → ✅ "Clean sans-serif typography, minimal color palette (navy #1a1a2e, white #ffffff, gray #94a3b8), ample whitespace, 8px grid system"
-   ❌ "Fast performance" → ✅ "Page load under 2 seconds on 3G, Time to Interactive under 3.5 seconds, Lighthouse score 90+"
-   ❌ "Good writing" → ✅ "Active voice, 3-4 sentence paragraphs, 8th-grade reading level, scannable with subheadings every 200 words"

### 2. Measurable Criteria

Always quantify when possible:

-   ❌ "High resolution" → ✅ "8K (7680×4320) resolution"
-   ❌ "Short response time" → ✅ "API responds within 200ms at p95"
-   ❌ "Comprehensive research" → ✅ "Analyze 15-20 peer-reviewed sources from last 5 years"

### 3. Context Establishment

Provide relevant background:

-   Audience (who will use/see this?)
-   Purpose (what should this achieve?)
-   Constraints (what are the limits?)
-   Environment (where/when will this be used?)

### 4. Examples Over Descriptions

Show, don't just tell:

-   ❌ "Write in a friendly tone"
-   ✅ "Write in a friendly tone. Example: 'Hey there! Let's dive into how this works' rather than 'This document explains the functionality'"

### 5. Error and Edge Cases

Consider failure modes:

-   "What happens if input is invalid?"
-   "How to handle edge cases?"
-   "What are the fallback behaviors?"

## Advanced Detection: Implicit Laziness

Some prompts appear detailed but are actually vague:

**False Precision:**

-   "Create a 500-word blog post" → Still missing audience, topic depth, tone, structure
-   "Generate a 1920x1080 image" → Size specified, but what's IN the image?
-   "Write a Python function with 3 parameters" → What does the function DO?

**Placeholder Language:**

-   "Something professional" → Define "professional"
-   "The usual style" → What is "usual"?
-   "Make it pop" → What does "pop" mean specifically?

**Assumed Context:**

-   "Like the last one" → References unavailable context
-   "You know what I mean" → Clarification needed
-   "The normal approach" → "Normal" for whom?

## Quick Reference: Transformation Checklist

Before delivering an optimized prompt, verify:

-   ✅ Subject/object clearly defined
-   ✅ Context and purpose stated
-   ✅ Constraints and requirements specified
-   ✅ Quality criteria measurable
-   ✅ Format and structure defined
-   ✅ Style and tone specified
-   ✅ Technical specs included (when relevant)
-   ✅ Examples provided (when helpful)
-   ✅ Error cases considered (for code/systems)

## Examples: Vague → Optimized

### Example 1: Image Generation

**Vague Prompt:**
"Create a logo for a tech startup"

**Identified Gaps:**

-   Missing: Industry focus, style preference, color requirements
-   Vague: What kind of tech? What values to convey?
-   Needs: Format specs, usage context, scalability requirements

**Optimized Prompt:**
Create a minimalist logo for an AI-powered cybersecurity startup named "ShieldAI". Design requirements: (1) Icon incorporating abstract shield geometry merged with neural network node pattern, (2) Wordmark in modern sans-serif font (similar to Inter or SF Pro), (3) Color palette: Deep blue (#0A2463) as primary, electric cyan (#00D9FF) as accent, (4) Must work in monochrome for print applications, (5) Scalable from 16x16px favicon to billboard size, (6) Conveys trust, innovation, and technical sophistication, (7) Avoid cliché lock/key imagery. Output: Vector format (SVG), with variations for light/dark backgrounds.

**Why This Is Better:**

-   Specific company context and industry
-   Clear visual requirements and constraints
-   Defined color system with hex codes
-   Technical specifications for deliverables
-   Scalability and usage requirements included

### Example 2: Code Generation

**Vague Prompt:**
"Write a function to validate emails"

**Identified Gaps:**

-   Missing: Language, validation rules, error handling
-   Vague: What counts as valid? What's the return format?
-   Needs: Edge cases, performance considerations, documentation

**Optimized Prompt:**
Create a Python function `validate_email(email: str) -> dict` that validates email addresses according to RFC 5322. Requirements: (1) Check format using regex pattern, (2) Verify domain has valid TLD from approved list, (3) Detect disposable email providers (list: tempmail.com, guerrillamail.com, 10minutemail.com), (4) Return dictionary with keys: `is_valid` (bool), `errors` (list of issues found), `warnings` (list of non-critical concerns like disposable domain), (5) Handle edge cases: Unicode characters, plus addressing, quoted strings, (6) Include comprehensive docstring with parameter descriptions and usage examples, (7) Add type hints for all inputs/outputs, (8) Performance: Process 1000 emails in under 100ms. Include 5 pytest test cases covering valid email, invalid format, disposable domain, Unicode, and empty string.

**Why This Is Better:**

-   Language and signature specified
-   Validation rules clearly defined
-   Error handling and return format detailed
-   Edge cases enumerated
-   Performance requirements quantified
-   Testing requirements included

### Example 3: Writing Task

**Vague Prompt:**
"Write about productivity"

**Identified Gaps:**

-   Missing: Audience, format, angle, length
-   Vague: What aspect of productivity? What goal?
-   Needs: Structure, tone, actionable takeaways

**Optimized Prompt:**
Write a 1,200-word blog post titled "The 5-Hour Productivity Myth: Why Working Less Creates Better Results" for mid-career professionals (ages 30-45) who feel overwhelmed by hustle culture. Structure: (1) Hook: Challenge common productivity advice with surprising research finding, (2) Problem: Define "productivity theater" vs actual output, (3) Solution: Present 3 evidence-based strategies with studies cited (deep work blocks, strategic rest, ruthless prioritization), (4) Implementation: Step-by-step guide for each strategy, (5) Obstacles: Address common objections and fears, (6) Call-to-action: 7-day challenge to test approach. Tone: Conversational but credible, empowering without being preachy. Style: Short paragraphs (3-4 sentences), subheadings every 250 words, bold key terms, include 2-3 data points per strategy. SEO: Target "productivity tips" with natural keyword variations. Reading level: 10th grade. Include one memorable metaphor comparing productive work to sprint vs marathon.

**Why This Is Better:**

-   Specific audience and purpose
-   Clear structure with sections defined
-   Tone and style specifications
-   Length and readability requirements
-   SEO considerations included
-   Actionable implementation focus

## When NOT to Optimize

Some prompts are intentionally open-ended:

-   Brainstorming: "Give me creative ideas for X"
-   Exploration: "What are different approaches to Y?"
-   General questions: "Explain the concept of Z"

**Don't over-optimize when:**

-   User wants broad exploration
-   Creative freedom is the goal
-   Question is genuinely open-ended
-   Prompt is already well-specified

## Key Principles

1. **Proactive Detection**: Identify vague prompts automatically, don't wait to be asked
2. **Universal Applicability**: Work across all domains, not just specialized ones
3. **Measured Optimization**: Add necessary details without overwhelming
4. **Preserve Intent**: Enhance clarity while maintaining user's original goal
5. **Actionable Output**: Deliver copy-paste ready prompts that work immediately
6. **Contextual Sensitivity**: Consider whether optimization is actually needed

## Integration with Memory

This skill leverages Claude's memory to:

-   Understand your typical use cases and domains
-   Adapt optimization style to your preferences
-   Reference your past successful prompts
-   Personalize based on your expertise level

## Success Metrics

A well-optimized prompt should:

-   Get better results from target AI systems
-   Require fewer iterations to achieve goals
-   Be reproducible and consistent
-   Serve as template for similar future prompts
-   Save time through upfront clarity
