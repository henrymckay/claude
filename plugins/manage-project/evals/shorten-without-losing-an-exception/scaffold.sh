#!/bin/bash
# An overgrown CLAUDE.md: repeats, default advice, one dead command, and exceptions worth keeping.
set -eu
mkdir -p src migrations
printf 'check:\n\tpython3 -m unittest\n\nserve:\n\tpython3 -m http.server 8010\n' > Makefile
printf 'export const app = 1\n' > src/app.js
printf 'CREATE TABLE booking (id INTEGER PRIMARY KEY);\n' > migrations/0001.sql
cat > CLAUDE.md <<'X'
# CLAUDE.md

This file provides guidance to Claude when working with the code in this repository. Please read it carefully before starting any task.

## Overview

This is the booking site for the village hall. It is a website that lets people book the village hall. The site is used by the people of the village to book the hall.

## General principles

- Write clean, readable and maintainable code.
- Follow best practices at all times.
- Be concise in your answers and avoid unnecessary words.
- Use meaningful variable names.
- Think carefully before making changes.
- Always make sure that the code works before saying that it works.
- Keep functions small and focused on doing one thing well.
- Handle errors appropriately.
- Match the style of the surrounding code.

## Commands

- Run the tests with `make test` before every commit.
- To run the site locally use `make serve`, which serves on port 8010.
- It is important that the tests are always run with `make test` before you commit anything.

## Database

- Never edit a migration that is already in `migrations/`. Always add a new one instead.
- The one exception is `0001.sql`, which may be edited until the hall's trial ends in March, because nobody has real data yet.
- When you change the database, add a new migration. Do not change the old migrations, since they have already been run.
- Times are stored in UTC and shown in local time.
- Remember that times in the database are in UTC, and the site shows local time.

## Bookings

- A booking is refused if it overlaps another one.
- The exception to that is the hall committee, whose bookings may overlap anyone's, since they share the small room.
- Bookings that overlap must be refused, so please make sure that the overlap check is always kept.
- Cancelled bookings are kept for 30 days and then deleted, except those with a deposit still owed, which are never deleted.
- Do not email anyone from a development machine. Emails must only be sent from the live site.
- Development machines should never send emails to real people.

## Style

- JavaScript is indented with tabs, not spaces.
- Please use tabs for JavaScript and not spaces.
- Write comments where they are helpful, and avoid comments that are not helpful.
- Commit messages should be clear and descriptive.

## Notes

- Please ask if you are unsure about anything.
- Thank you for helping with this project!
X
