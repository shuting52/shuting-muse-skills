---
name: post_to_skill
description: Aiden's standing pipeline for turning a good X post/tutorial into (1) his own original viewpoint post and (2) a working custom skill. Use when Aiden sends or picks a post from the Muse 采用窗口 and wants to learn it, post about it, and skill-ify it.
---

# Post → Post + Skill Pipeline

Established 2026-12-13 after the first full run: Eric @LiEvancool's
tutorial was collected into the Muse 采用窗口, adopted, distilled into
the `video_remake_1to1` skill, and written up as Aiden's own post.
Aiden wants this as the repeatable loop for AI-track content.

## The loop

1. **Collect** — Daily 07:00 collection fills the Muse 采用窗口
   (space slug `muse-cai-yong-chuang-kou`) with cards: X posts from the
   past 24h mentioning Muse, likes ≥20, bookmarks ≥5, deduped.
   Engine: muse_skill_scout skill + browser discovery hybrid.
2. **Pick** — Aiden picks a card. Mark it `considering` in the window.
3. **Read the original** — Read the full post and author replies via
   Aiden's Chrome. Report structure and method in paraphrase; never
   transcribe long verbatim passages or template text.
4. **Adoption consult** — Write an adoption draft: what it does, what
   is useful for Aiden (AI video/IP business, X operations, Space),
   what is redundant or risky, cost, recommended scope. Open a side
   chat for the decision when the scope is non-trivial. Aiden decides;
   nothing installs before his explicit yes.
5. **Build the skill** — Distill the method into a custom skill under
   `~/workspace/custom-skills/<name>/SKILL.md`, rewritten in our own
   words, source credited with link. If the method needs tooling
   (measurement scripts, checkers), write our own implementation and
   test it on real workspace files before claiming it works.
   Third-party code from the post/repo: review before running,
   install only on Aiden's explicit approval.
6. **Mark adopted** — Update the card status to `adopted` only after
   the skill is built and tested.
7. **Draft Aiden's post** — Original, viewpoint-first, based on his
   real experience of adopting it tonight, detailed when he asks,
   source link credited at the end, closing question for comments.
   Never distill-and-repost the original; never around 蓝V变现.
   Aiden posts it himself; never auto-post.

## Boundaries

- Methods and ideas can be learned and re-implemented; expression
  (verbatim templates, instruction text, long passages) stays the
  author's. Credit with a link in both the skill file and the post.
- A post being popular does not make its claims true. Note when
  effect data is qualitative and plan a real test on Aiden's next
  piece of work.
- Collecting is not adopting; adopting is not installing third-party
  code. Each step needs its own yes.
