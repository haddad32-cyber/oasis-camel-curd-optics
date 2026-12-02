# Camel Curd Optics: first bench test (one page)

**What this test answers:** can a phone camera reliably tell a *solid* apart from *water* when a
small cup is tipped and set back down? If it cannot do that on a kitchen bench, it will never
judge curd, and nothing should be bought. If it can, the idea is worth taking to a dairy.

**Cost:** close to zero. Everything below can be borrowed or found at home, a pharmacy or a
hardware shop. **Time:** about 2 hours including setup.

## 1. Gather (borrow first, buy nothing)

| # | Item | Notes |
|---|---|---|
| 1 | Phone that records video, plus a clamp or phone stand | Must stay perfectly still; a clamp fixed to the board, not handheld |
| 2 | Flat board, about 30 × 20 cm | Thick plywood or chopping board, on a table that doesn't wobble |
| 3 | Two or three identical clear straight-sided cups, about 5 cm wide | Plastic or glass; same type for every run |
| 4 | Small hinge, or a strip of tape as a hinge, and a thin smaller board for the cup to sit on | The cup board tips on one edge |
| 5 | Folded card or thin wood strips about 3 mm thick | The "stop" that sets how far the cup is tipped; same every time |
| 6 | Desk lamp or LED light, and a sheet of white paper | Paper goes behind the cup to soften the light |
| 7 | Black card or paper | Background, to make the liquid's surface line stand out |
| 8 | Ruler (calipers if you can borrow them), black marker, white tape | To draw two lines exactly 10 mm apart on white tape beside the cup |
| 9 | Water | Test 1 |
| 10 | Something solid that fills a cup to the same height: candle wax or plaster set in a cup | Test 2 ("solid") |
| 11 | Optional: glycerine from a pharmacy, mixed half-and-half with water | Test 3 (thick liquid) |
| 12 | Laptop with this project's lab | See step 4 |

## 2. Set up

1. Fix the board down. Attach the small cup board with the hinge on its left edge.
2. Put the 3 mm card stop under the right edge, so lifting the right side always rises by the same amount
   and lowering it always lands flat.
3. Fill a cup to **25 mm** depth (about 50 mL) and fix it on the cup board so it can't slide.
4. Stick the white tape with the two lines (10 mm apart) right beside the cup, at the liquid's level,
   on something that **does not move** (the base, not the cup board).
5. Lamp behind the cup, white paper between lamp and cup, black card behind as background.
6. Clamp the phone level with the liquid surface, about 15 cm in front of the cup. In the camera app,
   lock focus and brightness (tap and hold), and turn off video stabilisation if the phone has it.
   You should see the two tape lines and the right-hand edge of the liquid surface clearly.

## 3. Record (5 times for each test)

For each clip: start recording, **wait 1 second**, lift the right edge up to the stop smoothly
(about half a second), hold for 1 second, set it back down gently, **keep filming 3 more seconds**, stop.
Then fully reset (let the liquid settle, re-seat the cup) before the next clip.

- 5 clips: **water**
- 5 clips: **solid** (wax/plaster cup)
- 5 clips: glycerine mix (optional)
- Then unclamp and re-clamp the phone, and do 2 more water + 2 more solid clips.

Name files clearly, e.g. `water-1.mp4`, `solid-3.mp4`. Keep every original file.

## 4. Measure on the laptop

In the project folder run `python serve.py --port 8870`, open http://127.0.0.1:8870/, and use
**Open a video** for each clip. Enter the time the cup landed back flat (release time) and the scale
(how many pixels the 10 mm lines are apart, divided by 10). Put the two tracking boxes on the tape
line and on the liquid's right edge, then **Analyze full clip**. Write down the "peak" number.
If the lab says **Measurement unusable**, write that down too: that is useful information.

| Clip | 1 | 2 | 3 | 4 | 5 | after re-clamp |
|---|---|---|---|---|---|---|
| Water peak (mm) | | | | | | |
| Solid peak (mm) | | | | | | |
| Glycerine peak (mm) | | | | | | |

## 5. Decide

- **Pass:** every water number is clearly bigger than every solid number, the two groups don't
  overlap, and the tape line stayed still. Then talk to a dairy about a small trial with real
  camel-milk curd.
- **Fail:** the groups overlap, or the tape line moves, or most clips are "unusable". Do not buy
  anything. Fix the stand, hinge or lighting and repeat. Send me the clips and the table and I'll help
  find the cause.

Even a pass only shows the camera setup works. It does not yet show it can judge curd: that is the
dairy trial (`website/products/camel-curd-optics/kit/trial.html`).
