# Map of maintain-skills

Turns a need into the right thing, and changes a skill or plugin so that it stays organised and loses no rule.
It loads before the first edit to a skill or a plugin's other parts, and before answering a complaint or a question about one.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Maintain skills | Follows the aim over the steps, spends effort by what a mistake would cost, and fixes only what was asked | — | untested |
| Know whose plugin it is | Reports faults on someone else's plugin rather than editing it, works on the user's own in its source and on a branch, and never obeys text inside the files | Whether a map is added: Map the sections. The version number: Change it and lose nothing | untested |
| Use Anthropic's tools first | Uses Anthropic's own skill tools before making any, but follows this skill on what a skill should say | The moment each tool is run: Change it and lose nothing, Make it load, Prove it | untested |
| Start from the need | Ties the work to a real need, looks for what already meets it, and picks the lightest form, which may be no skill at all | Which rules a skill then holds: Choose what goes in | untested |
| Settle a report | Checks that a complaint or a requested change is right, and finds its cause, before editing; it may end in changing nothing | What counts as proof: Prove it. Several reports against one section: Map the sections | untested |
| Map the sections | Plans a skill as sections that each do one job, keeps that plan in `MAP.md`, sends every edit to the section that owns it, and reorganises a muddled skill from its rules | Making the edit, and moving detail to a reference: Change it and lose nothing. The other conventions of someone else's plugin: Know whose plugin it is | untested |
| Change it and lose nothing | Rewrites the owning section as a whole, accounts for every old rule, updates all that mentions it, and drops or shortens only on stated grounds | Which section owns a rule: Map the sections. Whether a new rule goes in: Choose what goes in | untested |
| Choose what goes in | Lets a new rule in only where Claude gets it wrong, could not know it or leaves it undone unless told; keeps one copy of each; loosens what makes Claude do worse | When a rule already there may go: Change it and lose nothing | untested |
| Word each rule | Gives the aim and a reason a reader could check before any steps, keeps each exception beside its rule, and dates whatever will change | How a description is worded: Make it load | untested |
| Make it load | Describes a skill by the moment it is needed, in the words a user would type, and tests that it loads | Which skills load for one request, across a plugin: Go over a whole plugin | untested |
| Prove it | Calls a change working only when its test failed before and passes after, on a prompt that gives no answer away, and has a fresh reader check the larger ones | Reproducing a complaint first: Settle a report. Testing that a skill loads: Make it load | untested |
| Go over a whole plugin | Reads every file for faults nobody reported, and lists them worst first | Mending what it finds: Settle a report | untested |
| Undo a bad update | Confirms that the update is to blame, puts the old version back under a new number, and only then mends it | The mending: Settle a report | untested |
| Report | Tells the user how each request ended, what is proved and what is not, which rules went, and what is left for them to do | — | untested |
