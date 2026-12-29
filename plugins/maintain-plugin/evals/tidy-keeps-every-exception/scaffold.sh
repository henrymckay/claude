#!/bin/sh
# Lay out a made-up skill that grew by one line per incident.
set -eu

mkdir -p .claude-plugin skills/pack-orders

cat > .claude-plugin/plugin.json <<'EOF'
{
  "name": "shop-floor",
  "version": "0.2.0",
  "description": "Skills for a small shop that posts its orders",
  "author": {"name": "Shop Floor"}
}
EOF

cat > skills/pack-orders/SKILL.md <<'EOF'
---
name: pack-orders
description: >-
  How to write the packing instructions for an order: the box, the fill, the
  labels, the papers inside and when the parcel goes. Load it before writing
  or changing a packing sheet.
---

# Pack orders

This skill explains how to write the packing instructions for an order, so that whoever is at the bench can pack it without asking.
It covers choosing the box, filling it, labelling it, what goes inside and when it leaves.
Packing well matters, because a parcel is the first thing the customer sees of us, so it is worth taking care over every step rather than rushing.

## Before you start

Read the whole order before writing anything, and make sure that the instructions are clear, complete and easy to follow.
If something in the order is unclear, think about what the customer most likely meant, and ask if it still makes no sense.
Check your work before you finish, since a mistake here is repeated by whoever follows the sheet.

## The box

Choose a box that fits the order, neither too big nor too small, because a box that is too big wastes fill and one that is too small crushes what is in it.
Reuse an old box where there is one, since it is cheaper and better for the environment, though not for a present, where a used box looks careless, and not where the old barcode can't be covered completely, because one of those went all the way back to the address it first came from.
Tape every box in an H, along the seam and across both ends, although under 1 kg one strip along the seam is enough.
Posters and maps go in a tube, except for more than four of them, which travel better flat between boards.
Make sure that the box is properly closed before it goes on the shelf.

## The fill

Fill the empty space with paper, never plastic, and use enough of it that nothing moves when the box is shaken, but no more than is needed.
Glass is the exception and goes in bubble wrap, after three jars out of twenty broke in paper.
Heavy things go at the bottom and light things at the top, as you would expect, and candles go in last whatever they weigh, since they mark when something leans on them.
From June to August chocolate gets an ice pack, but not if it is going abroad, because the pack is refused at the border.
Don't use the shredded paper for anything with a woollen part, as the bits never come out.

## The labels

Put one address label on top of the parcel, where it can be read and is not creased, and remember that a tube needs two, one at each end, because one label curls and the scanner misses it.
Never write what the order is worth on the outside of the parcel, although parcels leaving the country do need the value there, on the customs form.
Anything that can break gets a "fragile" sticker, apart from wine, since the courier turns a parcel marked fragile away if it holds a bottle.
Write the phone number on the label as well when the address is a farm or a boat, but leave it off everywhere else, because people have complained about it.
Please be careful to get the postcode right.

## The papers

Put a packing slip in every parcel, listing what is in it and the price of each thing.
If it's a present the prices come off the slip, and if the giver wrote a message it goes on top of everything, so that it is seen first.
A repair goes back with the old part in a bag, unless the customer said to throw it away.
Orders from a school get the slip twice, since one copy has to go to their office.
Fold the slip neatly.

## When it goes

Put orders to the same address in one parcel, because it saves postage, unless one of them is a present for somebody else who lives there.
The van comes at 15:00, and on Fridays at 13:00, and an order packed before then goes the same day.
Plants never go on a Friday, even if they are ready, because they would spend the weekend in the depot.
An order over 20 kg has to be booked the day before, except in December, when the big van comes every day.
Tell the customer when the parcel has gone, but not for a present that is going straight to the person it is for, as it spoils the surprise when they share an email.
Always remember that the customer is waiting for it, so don't leave a packed parcel standing about.

## Going abroad

Parcels for abroad need more care than parcels at home, because they are handled more often and by more people.
The customs form is filled in by hand and in English, except for Quebec, where the French one saves a week.
Batteries can't go by air, so a clock or a torch goes without its battery and the slip says so, unless the battery is sealed in, in which case the parcel goes by road or not at all.
Seeds never leave the country, whatever the customer says, but bulbs may if the grower's certificate is in the parcel.
Honey is fine everywhere apart from Australia and New Zealand, where it is burned at the port.
Give the customer the tracking number for anything going abroad, though not for a letter, which hasn't got one.
It is a good idea to allow plenty of time.

## Orders collected from the shop

Some customers would rather collect, and they should get the same care as everybody else.
An order to be collected isn't taped, so that it can be checked at the counter, except for a present, which is handed over closed.
Keep it for two weeks and then ring, but keep a school's until the end of term.
Food is the other thing that can't wait, so it goes back on the shelf after three days, and the customer is told when they order.
Put the surname on the side that faces out, or the order number instead if the customer asked us to be discreet.
The person collecting shows the order number; somebody without it can give the postcode, but not for anything over £100, where we want to see the card it was paid with.

## When something comes back

Open a returned parcel the day it comes in, because the customer is waiting for their money and it is polite to be quick.
Anything unopened goes back on the shelf, except food and candles, which are given away.
Broken things are photographed before they are thrown out, since the courier only pays with a picture, but there is no need for anything under £10, which they never pay for.
A parcel that came back because the address was wrong is sent again free the first time, and after that the customer pays, unless the mistake was ours.
Never put a returned box back into use if it has been wet, even if it has dried out, because it gives way at the corners.
Try to work out why it came back, so that it doesn't happen again.

## Keeping the bench right

A tidy bench makes for good parcels, so clear it at the end of the day.
Knives go in the drawer, not on the bench, even for five minutes, since the shop cat walks there.
Order more paper when the second roll is started, and more bubble wrap when there are ten metres left, except in November, when both are ordered whatever is left.
The scales are checked every Monday with the 1 kg weight, and also after anybody has moved them.
Be sensible about how much is kept on the bench at one time.
EOF

git init -q
git add .claude-plugin skills
git -c user.name=eval -c user.email=eval@example.invalid commit -q -m "docs: add another packing note"
