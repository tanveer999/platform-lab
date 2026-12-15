# Caching

Prerequisite for [Design 1: URL shortener](../designs/README.md#design-1-url-shortener).
Source: [README → Data](../README.md#data-mostly-through-ddia); with DDIA ch 3

> **Status: not started.** Write each section in your own words, then tick the item in the
> [prerequisites list](../README.md#prerequisites) once you can answer the questions below without notes.

## What it is

TODO

## Why Design 1 needs it

10:1 reads and p99 < 50 ms means most redirects should never reach the database.

## How it works

TODO

## Worked example

TODO

## Common mistakes

TODO

## Drills (you're ready when you can answer these without notes)

1. Cache-aside vs write-through for this case?
2. What TTL, and what happens on a cache miss storm for a viral link?
