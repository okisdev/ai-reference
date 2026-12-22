# Rejected body

A draft that compiles into a PR and still gets rewritten by the user. Compare yours against it before creating.

````
Title: Feat: Add Recap Activity Skill

## Summary

This PR adds a new skill - it lets you recap activity across GitHub, Vercel
and the local machine, which is super useful for weekly reports.

- [x] Tested
- [x] Works on Linux

Closes #12

[a Co-Authored-By trailer naming a coding tool]
````

Why each part fails:

- `Feat: Add Recap Activity Skill` and `## Summary`: titles and headings are lowercase.
- `skill - it lets you`: a hyphen stands in for sentence punctuation.
- The paragraph is hard-wrapped.
- `super useful for weekly reports`: it sells the change instead of naming the mechanism a reviewer checks.
- `- [x] Tested` and `- [x] Works on Linux`: neither names its command or result, and the second was never run.
- `Closes #12` at the bottom: the closes line comes first, with a lowercase keyword.
- The trailer: nothing in the PR says how it was made.
