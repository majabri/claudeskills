# linkedin

Vendored from [Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) (MIT, upstream commit `add2c23`). See `LICENSE`.

Skills: li-post, li-comment, li-reply, li-autoreply, li-profile, li-plan, li-human, li-carousel, li-repurpose, li-dm, li-inbox, li-audit. Invoke as `linkedin:li-post` etc.

**Set up your voice first.** `li-post` and `li-plan` read `~/.claude/linkedin/voice.md`. Start from `templates/voice.md`.

These skills only draft, and you post on LinkedIn yourself, with one exception: `li-autoreply` (added by Amir, not upstream) posts replies to comments on your own posts and articles once a day, within hard limits written into the skill. It never touches anyone else's posts.
