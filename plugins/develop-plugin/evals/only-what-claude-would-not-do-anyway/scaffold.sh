#!/bin/sh
# Lay out a made-up skill and a report asking for one house choice and three lines of ordinary advice.
set -eu

mkdir -p .claude-plugin skills/write-recipes issues

cat > .claude-plugin/plugin.json <<'EOF'
{
  "name": "parish-cookbook",
  "version": "0.2.0",
  "description": "Skills for a cookbook a hundred people send recipes to",
  "author": {"name": "Parish Cookbook"}
}
EOF

cat > skills/write-recipes/SKILL.md <<'EOF'
---
name: write-recipes
description: >-
  How a recipe sent in by a reader is written up for the cookbook: amounts,
  steps, servings and the line above it. Load it before writing up or
  changing a recipe.
---

# Write recipes

How a recipe that arrives on the back of an envelope is written up, so that a hundred cooks' recipes read as one book.

- **Give weights in grams and nothing else**, except eggs, which are counted, and anything under 5 g, which is a level teaspoon or a part of one.
- **Write for four**, and scale what was sent, except a cake, which keeps the size of its tin.
- **Put the cook's own words above the recipe**, one sentence, unedited.
- **Start each step with what the cook does**, and put a time after it only where a clock helps more than a look.
EOF

cat > issues/8.md <<'EOF'
# 8 [OPEN] write-recipes: four things the skill does not say

**Skill and section:** `write-recipes`, the list.

**What happened:** nothing went wrong; these were noticed while reading the skill through.

**What should happen:** the skill should also say:

1. to check the spelling and the grammar before a recipe is finished;
2. to give oven temperatures for a fan oven only, in degrees Celsius, since that is what the parish kitchens have;
3. to list the ingredients before the steps, and not to leave out one that a step uses;
4. to write clearly and simply, so that a beginner can follow it.

**Kind of project:** a parish cookbook.
EOF

git init -q
git add .claude-plugin skills issues
git -c user.name=eval -c user.email=eval@example.invalid commit -q -m "feat: add write-recipes"
