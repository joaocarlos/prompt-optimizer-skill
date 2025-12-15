# Changelog

All notable changes to the Prompt Optimizer skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-12-15

### Added

-   **Proactive detection**: Skill now automatically triggers on lazy prompts without being explicitly invoked
-   **Universal lazy patterns**: Comprehensive pattern recognition across all domains
-   **Domain-specific detection**: Specialized patterns for images, code, writing, and research
-   **Implicit laziness detection**: Catches false precision, placeholder language, and assumed context
-   **Enhanced description**: Detailed trigger specification with concrete examples in YAML frontmatter
-   **"When NOT to Optimize"**: Clear boundaries for when optimization is inappropriate
-   **Advanced detection section**: Edge case handling and nuanced pattern recognition
-   **Integration with memory**: Leverages Claude's memory system for personalization

### Changed

-   **Complete refocus**: From reactive optimization tool to proactive lazy prompt detector
-   **Description enhancement**: From general optimization to specific lazy pattern detection with examples
-   **Triggering mechanism**: Now automatic rather than requiring explicit request
-   **Examples structure**: More comprehensive before/after transformations
-   **Methodology emphasis**: Clearer 3-step process with domain-specific guides
-   **Word count**: Optimized to 1,913 words (more efficient than v1.0)

### Removed

-   Generic "prompt engineering" focus (too reactive)
-   Need for explicit invocation in most cases
-   Redundant explanations (following "concise is key" principle)

### Fixed

-   Triggering reliability: Now activates consistently on lazy prompts
-   Domain coverage: Explicitly covers all domains (not just some)
-   Context efficiency: Better token usage while maintaining comprehensive guidance

## [1.0.0] - 2025-12-14

### Added

-   Initial release
-   Basic prompt optimization capabilities
-   3-step methodology (Analyze → Optimize → Deliver)
-   Domain-specific patterns (image, writing, code, research)
-   Three comprehensive examples
-   Optimization principles
-   Advanced patterns (meta-prompting, few-shot, chain-of-thought)
-   Enhancement options pattern

### Notes

-   Reactive approach: Required explicit user request
-   General optimization: Not specifically focused on lazy prompt detection
-   Solid foundation but lacked proactive triggering

---

## Version Comparison

| Feature             | v1.0                 | v2.0                        |
| ------------------- | -------------------- | --------------------------- |
| Primary Focus       | General optimization | Lazy prompt detection       |
| Triggering          | Manual (reactive)    | Automatic (proactive)       |
| Word Count          | ~2,600               | 1,913 (more efficient)      |
| Pattern Recognition | Basic                | Comprehensive + advanced    |
| Description Detail  | Good                 | Excellent (with examples)   |
| Domain Coverage     | Implicit             | Explicit across ALL domains |
| Best For            | Explicit requests    | Automatic improvement       |

---

## Planned for [2.1.0]

### Under Consideration

-   Output format template (for consistency)
-   Common pitfalls section (if users make frequent mistakes)
-   Enhanced pattern detection based on user feedback
-   Version history in skill body

### To Evaluate

-   User feedback from real-world usage
-   Pattern detection accuracy
-   False positive rate
-   Domain coverage gaps

---

## Planned for [3.0.0]

### Long-term Vision

-   Learning from user's successful prompts
-   Industry-specific optimization templates
-   A/B testing and comparison framework
-   Prompt version history and iteration tracking
-   Integration with prompt libraries

---

## How to Update

### From v1.0 to v2.0

1. Remove v1.0 skill from Claude settings
2. Download v2.0 from releases page
3. Upload v2.0 to Claude (Settings → Skills → Upload)
4. No migration needed - start using immediately

### Future Updates

-   Check releases page for new versions
-   Read changelog for breaking changes
-   Follow update instructions in release notes

---

## Release Notes Format

Each release includes:

-   `.skill` file (installable skill)
-   `README.md` (installation and usage guide)
-   `CHANGELOG.md` (this file)
-   `LICENSE` (MIT License)
-   Documentation files (comprehensive guides)

---

## Support

For questions, issues, or feature requests:

-   Open an issue on GitHub
-   Check documentation in `docs/` folder
-   Review existing issues for solutions

---

[2.0.0]: https://github.com/yourusername/prompt-optimizer/releases/tag/v2.0.0
[2.1.0]: https://github.com/yourusername/prompt-optimizer/milestone/1
[3.0.0]: https://github.com/yourusername/prompt-optimizer/milestone/2
