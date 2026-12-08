# Final Part 1 - Applied Algorithm Solutions

Name: [Aiden Canon]

## Run

```powershell
python task_a_badge_scans.py
python task_b_service_routes.py
python task_c_support_ranking.py
python test_part_1.py
```

## Work Notes

- A - Comparison: [A direct method checks each scan against an earlier one so its work can grow. The set method uses membership checks to track seen and reported IDs making it faster as the list grows but uses extra memory for that.]

- B - Route: [ BFS find a route with the least amount of connections. The graph does not include distance or time of travel so that route actually may not be the shortest or fastest.]

- C - Repair: [The ranking uses weighted matched tags divided by the weighted union tag and includes every resource before sorting and applying the limit. ]

- C - Limit: [A high score can mean that tags overlap under the formula it does not prove information is accurate or that the recommendation will solve someones issue.]

- Debugging/testing: [On my tests i was getting an error with task a was not exactly telling me task a but it was associated with that so i checked the code and had records spelt wrong meaning it was not pulling the data correctly. ]

Keep these brief in your own words. Include any additional assumption needed to
understand your work; detailed results stay in the app/tests.

## Assistance

[Identify the supplied starter/helpers and other references or help actually used.
For AI help, state its purpose and what you checked, changed or rejected. No AI use
is required.]

- Any starters that were there i did use.
- I also looked back at some code previously used by cash for support to better understand how to set it up.
- Finally No AI Was Used.

## Instructor Comments

### Quality Work

- Both badge-scan approaches report R204, R101, and R330 in first-repeat order. Your tests also cover badge identity, repeated occurrences, and unchanged input.
- Your BFS returns the required three-connection route and reroutes correctly when Shortcut is closed; the tests also check blocked endpoints and no-route cases.
- You repaired the support ranking so all candidates are scored before the limit, and the displayed H04/H05 values match the weighted-union rule. Your tests check independent scores, ordering, boundaries, and source preservation.

### Suggested Improvements

- Your C note accurately describes weighted matched tags over the weighted union and ranking before applying the limit. Make the repair evidence more explicit by naming the corrected top two (H01, H03) and the independently checked H05 score (4/8 = 0.5). Keep the limit clear: a tag score does not establish source quality or a successful support resolution.
- Your assistance note identifies the starter, a prior code reference, and that you did not use AI. Add which behavior you independently checked or changed after consulting that reference. Your debugging note usefully identifies the `records` spelling issue; briefly state how you confirmed the correction.
- The filled personal notes are in `README_Template.md`, while the folder's `README.md` is the supplied starter/output guide. The instructions request a personal `README.md`; You should have renamed the filled notes to that filename before submitting and keep the guide separate.
