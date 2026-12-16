# Variants — 3 A.M. outage status page

Rubric (kit judge, in order): (1) names outage/status/3 a.m., (2) keeps reader steady, (3) real laugh particular to a 3 a.m. outage, (4) lands in one breath / screenshot-worthy, (5) honest and useful, no pretending the fix is in.

## Candidates (26)

1. (122 chars) 3 a.m.: we're down, your data is safe, the bad deploy is cornered, updates every 15 minutes, and for once DNS is innocent.
2. (112 chars) 3 a.m.: production is down, your data is safe, we've cornered the bad deploy, and for once it really wasn't DNS.
3. (114 chars) 3 a.m. status: we're down, your data isn't, the on-call has found the bad deploy and is politely escorting it out.
4. (121 chars) It's 3 a.m., production is down, your data is safe, and we've identified the culprit: a deploy that should have slept in.
5. (114 chars) Production took an unscheduled nap at 3 a.m.; your data is safe, we're waking it gently, updates every 15 minutes.
6. (106 chars) 3 a.m.: we're down, not out; your data is safe, the bad config is cornered, and nobody is blaming DNS yet.
7. (116 chars) We're down at 3 a.m., your data is safe, coffee is deployed, the rollback is not, and updates come every 15 minutes.
8. (115 chars) 3 a.m. update: production is resting horizontally, your data is upright, and the on-call is negotiating its return.
9. (103 chars) Yes, it's down. No, your data isn't. It's 3 a.m., we're on it, and the next update lands in 15 minutes.
10. (103 chars) 3 a.m.: the site is down, the database is calm, the deploy is suspect, and the humans are now vertical.
11. (111 chars) Production is down at 3 a.m.; we're awake so you don't have to be, your data is safe, updates every 15 minutes.
12. (101 chars) 3 a.m. status: one bad deploy, zero lost data, two engineers awake, and a rollback with its shoes on.
13. (108 chars) We found the outage at 3 a.m. before it found your data; we're down, working, and updating every 15 minutes.
14. (111 chars) The status page is up at 3 a.m. so the site can be down honestly; your data is safe and the fix is in progress.
15. (106 chars) 3 a.m.: production has left the chat, your data has not, and we're bringing production back with receipts.
16. (110 chars) Down at 3 a.m., data safe, cause narrowed to a deploy that arrived dressed as a 'small change.' Updates in 15.
17. (115 chars) 3 a.m.: we're down, your data is safe, the logs are confessing, and the fix is being checked twice before it ships.
18. (114 chars) Production is down, panic is not on the roadmap, your data is safe, and the on-call is already three coffees deep.
19. (107 chars) 3 a.m. update: still down, still honest, data safe, bad deploy identified, next update in 15 minutes sharp.
20. (114 chars) We're down at 3 a.m. because a config believed in itself too much; your data is safe and the rollback is underway.
21. (106 chars) 3 a.m.: the outage is real, the data loss is not, the culprit is cornered, and DNS has an alibi this time.
22. (113 chars) Site's down, data's safe, humans are awake, deploy is detained for questioning; next 3 a.m. update in 15 minutes.
23. (116 chars) 3 a.m.: production is down for an unscheduled staring contest with a database; your data is safe, we're intervening.
24. (115 chars) Down, not disappearing: at 3 a.m. your data is safe, the bad release is found, and updates arrive every 15 minutes.
25. (112 chars) 3 a.m. status: we're down, you're covered, the fix is not rushed, and the deploy responsible has been uninvited.
26. (110 chars) Production chose 3 a.m. to be dramatic; your data stayed calm, so did we, and updates follow every 15 minutes.

## Screening

- Cut pure-joke lines with no reassurance or next step (fail rubric 2/5): horizontal-rest, left-the-chat, staring-contest variants are funny but say less about data safety or update cadence.
- Cut generic calm lines (fail rubric 3): 'panic is not on the roadmap' and 'awake so you don't have to be' could fit any incident.
- Finalists: #2 (DNS twist, no cadence), #3 (escorting deploy out, no cadence), #6 (DNS 'yet', no data cadence), #21 (DNS alibi, no cadence).
- Winner #1: only finalist stacking all five — 3 a.m. + down, data safe, bad deploy cornered (known cause, fix not claimed), 15-minute update cadence (useful), and the dry DNS-innocent twist last. 122 chars, one breath, ASCII only (smaller bytes on tie-break).

## Final (122 chars)

`3 a.m.: we're down, your data is safe, the bad deploy is cornered, updates every 15 minutes, and for once DNS is innocent.`
