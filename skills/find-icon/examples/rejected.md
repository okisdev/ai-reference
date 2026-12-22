# Rejected delivery

A delivery that builds and gets sent back. Compare yours against it before reporting.

````
Added GitHub and settings icons. I wrote the GitHub octocat path from memory since it is standard, imported GithubIcon from lucide-react, and used the gear emoji for settings. Gave the logo a blue fill and a rounded gray background so it matches the buttons. Should work.
````

Why each part fails:

- `wrote the GitHub octocat path from memory`: a long path typed by hand comes out wrong.
- `imported GithubIcon from lucide-react`: lucide-react 1.0 removed all brand icons, and a build that skips type errors renders the missing member as nothing.
- `the gear emoji for settings`: an emoji is not an icon, and lucide has `Settings`.
- `a blue fill and a rounded gray background`: a mono mark follows `currentColor`, and no icon sits in a background chip.
- `Should work.`: the typecheck never ran, and no source or identifier is named for either target.
