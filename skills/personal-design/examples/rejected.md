# Runs that get stopped

## Every platform

- `Kept the page as the default list, as the default says`, beside an empty half pane: a default applied without looking at the room (Principle 3, Patterns: rows or cards).
- `Every section rendered as the same header and row list for consistency`: a template, not a design for this product.
- `Copied the reference dashboard's layout and its square cards`: a reference is re-expressed in our components (Principle 20).
- `Read only the web file, since the change is in the desktop app`, for a component the phone app draws too: each platform the change reaches has its own file.

## Web

- `Removed region and reachability from every row since they are the same on most`: the group says the shared value once, and it stays on screen (Principle 2).
- `Added a hairline under the top bar and between every band`: chrome is told apart by ground and radius, and a bar over scrolling content fades (Principles 6 and 7).
- `Set the body to 13 on 18 over mokiea's 13 on 20, because web.md says so`: a kit's values win over the defaults here (web.md, On mokiea).
- `This Electron app sits on a Mac, so I applied the Mac file's SwiftUI sizes in CSS`: a web stack follows the web file, and the Mac file is only a reference for its window.

## iOS

- `A stock navigation bar with a large title and a grouped Form for settings, since iOS expects it`: the product draws its own screen (ios.md, Principle 1).
- `Dropped the tab bar because a permanent strip costs space`, for two places visited daily: the strip pays for itself when people move between the places in one session (ios.md, Moves).
- `A title dropdown switches between the two places`: a dropdown hides the places the person moves between.
- `Brought the desktop activity page over as it is`: a phone surface is laid out again for the phone (ios.md, Principle 8).
- `Rows at 36 to keep it dense like the desktop`: touch targets are at least 44 on iOS.

## macOS

- `Each of the popover's five facts gets its own soft card`: a card per small section reads as clutter (macos.md, Principle 6).
- `Rows inside the card light up across their full width on hover`: content rows take no hover fill; their commands fade in at the row's end (taste, Patterns: hover).
- `The feature button stays flat beside the glass plus button`: floating controls take glass together (macos.md, Principle 5).
- `Used confirmationDialog and a SwiftUI Form because they are quick`: the product's components draw every surface (swift.md, Principle 1).
