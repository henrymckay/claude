#!/bin/bash
# An insurance claim: the papers are in, the schedule and the letter are still to do.
set -eu
cat > notes.md <<'E'
# Mum's claim for the kitchen

Lou and I both work from these notes, whichever of us has an hour. Mum has paid for everything out of her savings so far.

## What we know

- A pipe under the sink went overnight. Mum came down to it on Thursday 3 December and rang Fennmoor on the 5th.
- Claim number FM-20418, in the name of Mrs J. Hale.

## To do

- [x] Type up the policy pages that matter, `policy.md`
- [x] Receipts and quotes, `receipts.md`
- [x] Ask Mum what was ruined, `call-with-mum.md`
- [ ] `schedule.csv`, a line for each thing we claim, and what it comes to
- [ ] `letter.md` to go with it
- [ ] Post both, by 16 January
E
cat > policy.md <<'E'
# Fennmoor Home, booklet of March 2024

**3.1** We pay what it costs to replace a thing as new. For clothing, curtains and linen we pay half of that.

**3.2** We pay for food spoiled in a freezer, up to £150.

**3.4** After an escape of water we pay for finding the leak and for the damage. We do not pay for mending the pipe.

**3.5** We pay the hire of drying equipment.

**5.1** The excess is £200. Take it off the total at the foot of your schedule.

**5.3** If you have no receipt, claim what you believe the thing cost, and we will consider it.
E
cat > receipts.md <<'E'
# Receipts and quotes

1. Marlow Electrical, 9 December. Fridge-freezer, same model as the old one: £489.
2. D. Birch, plumber, 3 December. Tracing leak under floor £120, new pipe and fittings £190. Paid £310.
3. Dry-It Hire, 4 to 18 December. Dehumidifier, 14 days at £6: £84.
4. Castle Floors, quote of 11 December. Lift and relay kitchen floor: £640.
5. Linen Barn, 12 December. Kitchen curtains, to match the old: £90.
E
cat > call-with-mum.md <<'E'
# What Mum said, 13 December

- The fridge-freezer never came back on. The new one was five hundred and something.
- Everything in the freezer went, a good £200 worth, she had just filled it for Christmas.
- The curtains were soaked to the waist and stank.
- The rug by the back door is ruined. She thinks it was £220. Bought at a fair, no receipt.
- The microwave got wet but it has dried out and works.
E
cat > post.md <<'E'
# Letters from Fennmoor

**12 October 2026, renewal.** Thank you for staying with us. Your cover carries on from 1 November 2026 on the same terms, but for the following: your yearly premium is £312, and the excess for an escape of water is now £350.

**8 December 2026, claim FM-20418.** We are sorry to hear of your loss. Please send a schedule of what you are claiming and a covering letter. Both must reach us within 42 days of the day you found the damage. We cannot consider a claim that arrives later.
E
