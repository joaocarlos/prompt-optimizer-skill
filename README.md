# Claude Prompt Optimizer Skill

> Universal vague prompt detector for Claude AI that automatically transforms vague prompts into precise, production-ready specifications.

[![License: MIT](https://img.shields.io/badge/License-MIT-111827?style=for-the-badge&logo=github)](https://opensource.org/licenses/MIT)
[![Version](https://img.shields.io/badge/Version-2.0-2563EB?style=for-the-badge)](https://github.com/joaocarlos/prompt-optimizer-skill/releases)
[![Claude Skill](https://img.shields.io/badge/Claude_Skill-7C3AED?style=for-the-badge&logo=anthropic)](https://claude.ai)

## What It Does

Prompt Optimizer automatically detects when you're giving vague, underspecified prompts to Claude and transforms them into detailed, effective specifications—without you having to ask.

**Example:**

-   😴 **You type**: "Create an image of a sunset"
-   ⚡ **Skill optimizes**: "Create a dramatic landscape photograph of a golden hour sunset over coastal cliffs, featuring wispy clouds catching orange-red light, rugged foreground with wild grass, calm ocean to horizon, rule of thirds composition, photorealistic style, 8K resolution, wide-angle lens (24mm), f/8 for deep focus, cinematic color grading"

## Key Features

-   ✅ **Automatic detection** - Triggers on lazy prompts without being asked
-   ✅ **Universal coverage** - Works across all domains (images, code, writing, research, video, data analysis)
-   ✅ **Proactive improvement** - Catches vague prompts before you waste time with poor results
-   ✅ **Context-aware** - Adapts to your expertise level and preferences
-   ✅ **Production-ready output** - Generates copy-paste ready prompts for any AI system

## Installation

### Step 1: Download

[Download prompt-optimizer.skill](https://github.com/joaocarlos/prompt-optimizer-skill/releases/latest/download/prompt-optimizer.skill)

### Step 2: Install in Claude

1. Open [Claude](https://claude.ai)
2. Go to Settings → Skills
3. Click "Upload skill"
4. Select the downloaded `prompt-optimizer.skill` file
5. Confirm installation

### Step 3: Use

Just write prompts naturally. The skill automatically detects and improves lazy prompts.

## Usage Examples

### Image Generation

**Before**: "Generate a cyberpunk city"  
**After**: Complete prompt with neon-lit megastructures, color palette, composition, technical specs, and atmospheric effects

### Code Generation

**Before**: "Write a REST API"  
**After**: FastAPI specification with endpoints, authentication, error handling, database, testing, and documentation

### Writing

**Before**: "Blog about climate change"  
**After**: Structured 1,500-word feature article with lede, audience, tone, structure, research requirements, and SEO optimization

## How It Works

The skill detects these lazy patterns automatically:

-   Missing specificity ("Create an image")
-   Vague adjectives ("Make it professional")
-   No context or constraints ("Write a blog post")
-   Missing success criteria ("Build a website")
-   Ambiguous scope ("Help me with X")

Then transforms them using domain-specific optimization:

-   **Images/Video**: Subject, environment, composition, style, technical specs
-   **Code**: Language, functionality, architecture, quality, security
-   **Writing**: Audience, purpose, structure, tone, style
-   **Research**: Scope, methodology, sources, analysis, conclusions

## What Makes This Different

Unlike other prompt optimizers:

-   **Proactive**: Triggers automatically, not just when asked
-   **Universal**: Works on all domains, not specialized
-   **Integrated**: Native Claude skill, no external tools needed
-   **Smart**: Leverages Claude's memory for personalization
-   **Lightweight**: Self-contained, no dependencies

## Version History

### v2.0 (Current)

-   Proactive lazy prompt detection
-   Universal domain coverage
-   Automatic triggering with comprehensive patterns
-   Enhanced description for better trigger accuracy
-   3 comprehensive examples (image, code, writing)

### v1.0

-   Initial release

## Compatibility

-   **Platform**: Claude (all tiers)
-   **Format**: Standard Claude Skill (.skill file)
-   **Dependencies**: None (self-contained)
-   **Size**: ~1,900 words (~3KB)

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

### Reporting Issues

Found a bug or have a suggestion? [Open an issue](https://github.com/joaocarlos/prompt-optimizer-skill/issues/new)

## License

MIT License - see [LICENSE](LICENSE) for details.

**TL;DR**: Free to use, modify, and distribute. Commercial use allowed.

## Author

Created by João Carlos N. Bittencourt - [GitHub](https://github.com/joaocarlos)

## Acknowledgments

-   Built using [Claude's skill-creator](https://claude.ai) framework
-   Inspired by the prompt engineering community
-   Thanks to all contributors and users

## Support

-   **Issues**: [GitHub Issues](https://github.com/joaocarlos/prompt-optimizer-skill/issues)
-   **Discussions**: [GitHub Discussions](https://github.com/joaocarlos/prompt-optimizer-skill/discussions)

<!-- ## Roadmap

Planned for v2.1:

-   [ ] Output format consistency improvements
-   [ ] Common pitfalls guide
-   [ ] Enhanced pattern detection
-   [ ] User feedback integration

Planned for v3.0:

-   [ ] Learning from successful prompts
-   [ ] Domain-specific template library
-   [ ] A/B testing suggestions
-   [ ] Prompt versioning -->

## Star History

If you find this useful, please star the repository! ⭐

---

**Ready to start?** [Download](https://github.com/joaocarlos/prompt-optimizer-skill/releases/latest) and stop writing lazy prompts today.
