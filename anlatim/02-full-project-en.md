# CS 423 Project — What we did and why, from start to finish

*17 December 2026 · English version of [02-projenin-tamami.md](02-projenin-tamami.md) · Source: the
`Barlassen/CS423-DocLoc` repository (code, report and result files)*

Simple language, but with the real technical terms. Each **bold term** is explained where it first
matters, and there is a [glossary](#16-glossary) at the end.

**Contents:** [1 Summary](#1-one-minute-summary) · [2 Expectations](#2-what-we-expected-and-what-we-found) ·
[3 Data](#3-data) · [4 Metrics](#4-how-we-measured) · [5 M1](#5-m1--contour-gürsel) ·
[6 M2](#6-m2--hough-cihangir) · [7 M3/M4 shared](#7-what-m3-and-m4-share-your-part) ·
[8 M3](#8-m3--segmentation) · [9 M4](#9-m4--corner-heatmaps) · [10 Training](#10-training) ·
[11 Results](#11-results) · [12 Error analysis](#12-error-analysis-cihangir) ·
[13 Limitations](#13-limitations-say-these-ourselves) · [14 Q&A](#14-likely-questions-and-answers) ·
[15 Cheat card](#15-cheat-card) · [16 Glossary](#16-glossary)

---

## 1. One-minute summary

When you scan a document with a phone, the app first finds the 4 corners of the page. Then it
flattens the page. If the corners are wrong, the scan is wrong. Finding the corners is called
**document localization**. Flattening the page is called **rectification**.

We compared **two classical and two learned methods** for localization. All four use the same data,
the same split and the same metrics.

| | Method | In one sentence | Who |
|---|---|---|---|
| **M1** | Contour | Find edges, take the largest closed shape, reduce it to 4 corners | Gürsel |
| **M2** | Hough | Find straight lines, intersect four of them, pick the best quadrilateral | Cihangir |
| **M3** | Segmentation (U-Net) | Ask every pixel "are you page?", then fit a quadrilateral to the mask | Barlas |
| **M4** | Corner heatmaps | Make one probability map per corner, then take its average position | Barlas |

**Main finding:** On test data similar to the training data (SmartDoc), M3 is clearly the best (0.984).
On a type of data it has never seen (MIDV-500, identity documents), the ranking changes: M2 is the best
(0.690) and M3 drops to 0.414.

**The lesson in one sentence:** A classical method breaks when its *assumption* breaks. A learned
method breaks when the image is *far from its training data*.

---

## 2. What we expected and what we found

We wrote our predictions in the proposal. This makes a good story for the presentation:

| Expectation | Result |
|---|---|
| M3 and M4 reach at least 0.95 on SmartDoc | ✅ M3 0.984, M4 0.952 (just above) |
| M1 and M2 match the learned methods on backgrounds 01–04 | ❌ They did not. M2 got 0.547 on background 04, M1 got 0.733 on 02 |
| Classical methods fall behind on background 05 | ✅ They collapsed: 0.197 and 0.120 |
| What happens on MIDV-500? (open question) | The learned methods dropped sharply and M2 took the lead |
| Only M2 can place a corner outside the frame | True, but it helped little in practice |
| Three test sets | ⚠️ Two. The campus photos were not collected in time; the report says so |

---

## 3. Data

### SmartDoc 2015: training, tuning and testing

- 6 document types × 5 pages × 5 backgrounds = **150 videos, 24,889 frames**. A4 pages, 1920×1080,
  filmed with a tablet.
- Every frame comes with the true position of the 4 corners. This is the **ground truth**.

| Split | Pages | Frames | Used for |
|---|---|---:|---|
| Train | 001–003 | 14,926 (every 5th → 3,018) | Training the networks |
| Validation | 004 | 4,908 | Tuning thresholds, choosing the best epoch |
| Test | 005 | 5,055 | Final measurement only |

**Why did we split by page?** Consecutive frames of a video are almost the same. With a random split by
frame, a near copy of a test frame would be in the training set, and the model could score well by
memorizing. This is called **data leakage**. The project guideline also asks us to avoid it.

**Why every 5th frame for training?** For the same reason: the skipped frames add little new
information but would make training five times longer. For testing we used every frame.

**Weak point:** The five backgrounds appear in all three splits. So SmartDoc measures generalization to
*new pages*, not to *new scenes*. That is why we also need MIDV-500.

### MIDV-500: testing only

- 10 of its 50 identity document types, 10 clips each = **3,000 frames**.
- Five conditions, two phones. The first letter is the condition, the second is the phone (S or A):
  **T** table · **K** keyboard · **H** in hand · **P** partly outside the frame · **C** cluttered background.
- No method was trained or tuned on this set. The change from training data to a different kind of test
  data is called **domain shift**.

---

## 4. How we measured

Every method has the same interface: `predict(image) → 4 corners`, or `None` for "not found". One
evaluation code scores all of them, so any difference comes from the method itself.

### JI (Jaccard index, also called IoU): the main metric

```
JI = area of overlap / area of union      (between the predicted and the true page)
1.0 = perfect match      0 = no overlap, or the method found nothing
```

- **Share of frames with JI ≥ 0.9:** how often is the scan really usable? The mean can hide this.
- **On SmartDoc, JI is computed in the document frame.** We first map the page to a flat rectangle with a
  homography. Otherwise the side closer to the camera would count more, because it covers more pixels.
  This is the official benchmark definition.
- **On MIDV-500, JI is computed in image coordinates.** So do not compare the numbers of the two sets
  directly. Compare the ranking inside each set.

### Corner error (CE)

The mean distance between predicted and true corners, divided by the page diagonal. M3 has 0.51%, which
is about half a percent of the diagonal.

- The order can start from any corner. We try all 4 **cyclic shifts** and keep the best one.
- **Be careful:** CE uses only frames with a detection. M2 found nothing in 496 SmartDoc frames. These
  frames count as 0 in its JI, but they are missing from its CE. Always read CE together with the number
  of missed detections.

### Rectification (shared step)

4 corners → **homography** → top-down view (`rectify.py`). The **aspect ratio** of the page is estimated
from the 4 corners (Zhang & He, 2007). This step is the same for all methods, so it does not affect the
comparison.

---

## 5. M1 — Contour (Gürsel)

**Assumption:** The page border is the largest closed shape in the image.

```
downscale (640 px) → grayscale → Gaussian blur → Canny → closing → contours → largest good quadrilateral
```

| Step | Why |
|---|---|
| **Gaussian blur** 5×5 | Reduces noise, so Canny does not report false edges |
| **Canny edge detection** | Finds places where brightness changes suddenly. High threshold `tc`, low threshold `tc/2` |
| **Morphological closing** (k×k) | Connects border pieces broken by a finger or glare |
| **Convex hull + Douglas-Peucker** | Simplifies a rough outline until 4 corners are left |

**Tuning:** **Grid search** over 81 combinations on the validation set → `tc = 30`, `k = 19`, JI 0.804.

**Where it breaks:** In a cluttered scene, the largest shape is not the page. On the cluttered MIDV-500
frames its JI is 0.078. Closing also joins the card with the texture behind it, so 72% of its MIDV-500
predictions are more than twice the size of the card.

---

## 6. M2 — Hough (Cihangir)

**Assumption:** The four sides of the page are straight lines. It does not need a closed shape. Seeing
part of a line is enough.

1. Same preprocessing and Canny edges as M1.
2. **Hough transform:** every edge pixel "votes" for the lines that could pass through it. A line with many
   votes is probably real. Even a broken side can collect enough votes.
3. Lines are split into **two orientation families** (the two pairs of opposite sides). Similar lines are
   merged, and the 16 strongest lines of each family are kept.
4. Take 2 lines from each family: C(16,2)² = **up to 14,400 candidate quadrilaterals**. The corners are the
   line intersections.
5. Score every candidate and choose the highest:

```
score = edge support × area^(1/4) × (1 − ½ · angle distortion)
        how much of     slightly        penalty when corners
        the side is     prefer larger   are far from 90°
        a real edge?    shapes
```

**Tuning:** `tc = 30`, Hough threshold `th = 50`, validation JI 0.800. It is a simplified version of the
method of Tropin et al. (2021).

**Strength:** Clutter. On the same MIDV-500 frames M1 gets 0.078 and M2 gets 0.761. It can also place a
corner outside the image.

**Where it breaks:** If the border is not visible (white paper on a light desk), there are no edge pixels to
vote. If another object has straight sides (a guitar neck, sticky notes), it may choose that object.

---

## 7. What M3 and M4 share (your part)

The two models use **the same encoder, the same input and the same training data**. Only the decoder, the
output and the loss are different. We did this on purpose: the comparison should be about "mask or corner
heatmaps?".

- **Input:** The image is resized to 384×384 without keeping the aspect ratio. Corners are divided by the
  image width and height, so they are stored as **normalized coordinates** between 0 and 1. One
  multiplication takes them back to the original image.
- **Encoder: MobileNetV3-Large.** The encoder extracts features from the image. This one is a light network
  designed for phones, which fits our problem.
- **Transfer learning:** The encoder starts from weights trained on ImageNet, not from zero. It already knows
  edges, textures and shapes. We **fine-tune** it for documents. This is a reasonable explanation for the fast
  learning with only 3,018 frames, but we did not test a model without pretraining.

**What is ready-made and what is ours?** (They may ask this.)

- *Ready-made:* the encoder (`timm`) and the U-Net of M3 (`segmentation_models_pytorch`).
- *Ours:* the M4 decoder, the losses, the mask-to-quadrilateral step, the augmentation and the training code.

---

## 8. M3 — Segmentation

Code: `docloc_learned/m3.py`

### Network

**Segmentation** means giving a class to every pixel. Here there are two classes: page and not page.

**U-Net** has two arms. The encoder makes the image smaller and answers "what is here?". The decoder goes
back to 384×384 and answers "where exactly?". **Skip connections** between them carry the fine details that
are lost when the image gets smaller. The output is the probability of "page" for every pixel.

### Loss: BCE + Dice

- **BCE (binary cross-entropy)** looks at each pixel separately: is the class correct?
- **Dice loss** looks at the whole mask: how well do the predicted and true masks overlap? If the page is
  small, a model could get a low BCE by saying "background everywhere". Dice prevents this.

### From mask to corners (post-processing)

1. Probability > 0.5 → **binary mask**.
2. Keep the largest **connected component**. If it covers less than 0.2% of the map, return "no detection".
3. Convex hull → Douglas-Peucker → 4 corners.
4. **Edge refinement:** one pixel at 384 px is about 5 pixels horizontally in the original frame. So we fit a
   **least-squares line** to the boundary points in the **middle 80%** of each side, and then recompute the
   corners as line intersections. We ignore the ends, so a finger on a corner does not pull the line.

**Limit:** The mask cannot go outside the image, so M3 cannot correctly place a corner that is out of the frame.

---

## 9. M4 — Corner heatmaps

Code: `docloc_learned/m4.py`

### Network

Encoder features at four scales are reduced to 64 channels and added together from coarse to fine. This is a
light decoder in the style of an **FPN (feature pyramid network)**. The output is **four 96×96 heatmaps**, one
per corner. It does not return to full resolution, so it is lighter than M3: 3.12M parameters against 6.69M.

### Soft-argmax: the most important idea

"Where is the highest point of the map?" The direct answer is **argmax**. It has two problems. It has no useful
gradient, so the network cannot learn through it. It also gives only whole pixels, and one heatmap pixel is 20
pixels horizontally in the original frame.

**Soft-argmax:** turn the map into probabilities with a **softmax** (they sum to 1), then take the **weighted
average of the positions**:

```
x = Σ probability(p) · x(p)        y = Σ probability(p) · y(p)

Example: 0.75 at x=10 and 0.25 at x=11 → x = 10.25   (sub-pixel accuracy)
```

It is **differentiable**, so the network can be trained **end to end**, directly on the corner error.

**Its weakness comes from the same idea.** If the network is not sure, the map spreads out. The average then
falls somewhere in the *middle*, not on a real corner. When all four corners move to the middle, the
quadrilateral shrinks. This fits what we see on MIDV-500: the median predicted area is only 0.20 of the true
area. M4 also always gives an answer; it cannot say "not found".

### Loss: L1 + 0.01 × heatmap loss

- **L1 loss:** the distance between predicted and true corner coordinates. This is the main goal.
- **Heatmap loss:** the map should look like a narrow **Gaussian** peak (σ = 2) around the true corner. L1 alone
  only checks the average, and a very wide map can also have the correct average.
- Corners outside the frame are left out of the heatmap loss, because the map cannot show them.

### M3 and M4 side by side

| | M3 | M4 |
|---|---|---|
| Network output | Page mask (384×384) | 4 corner heatmaps (96×96) |
| How we get corners | With geometry, after the network | From the network itself, end to end |
| Where the information comes from | All pixels of the page | Only the corners |
| Parameters / single-thread CPU time | 6.69M / 157 ms | 3.12M / 64 ms |
| Can it say "not found"? | Yes | No |

---

## 10. Training

| Setting | Value | Why |
|---|---|---|
| **Optimizer** | AdamW, learning rate 5e-4, weight decay 1e-4 | Common for fine-tuning; weight decay reduces memorizing |
| **Learning rate schedule** | Cosine decay | Big steps first, small steps at the end |
| **Batch size** | 16 | Laptop memory |
| **Epochs** | M3: 6, M4: 12 | About 25 minutes per run, so both get an equal time budget |
| **Model selection** | Epoch with the best validation JI | The test set is never used for choosing |
| **Random seeds** | 0, 1, 2 | One run can be luck; we report mean ± standard deviation |
| **Hardware** | Apple M2 GPU, 150.6 minutes for all six runs | The guideline asks for the compute budget |

**Data augmentation:** random rotation (±10°), scale, shift, corner jitter, brightness, contrast, colour and
blur. The model sees a slightly different version of each frame every time. When the image is warped, the
corners move with the same homography and the mask is drawn again from the corners, so all three always match.

**What the logs show:**

- M3 reached validation JI 0.98 after the first epoch and changed little later. Final: 0.9870 ± 0.0004.
- M4: 0.9707 ± 0.0066. Its last training loss is about 0.002 and its validation loss about 0.02. This ten-times
  gap is a sign of **overfitting**. Its seeds also differ more than those of M3.

---

## 11. Results

### Main table

| | SmartDoc JI | ≥0.9 | CE | MIDV-500 JI | ≥0.9 | CPU (1 thread) |
|---|---:|---:|---:|---:|---:|---:|
| M1 | 0.782 | 75.0% | 24.98% | 0.242 | 0.1% | **4.3 ms** |
| M2 | 0.767 | 67.3% | 10.49% | **0.690** | **53.6%** | 14.0 ms |
| M3 | **0.984 ± 0.001** | **97.9%** | **0.51%** | 0.414 ± 0.092 | 9.7% | 156.9 ms |
| M4 | 0.952 ± 0.004 | 94.5% | 1.72% | 0.275 ± 0.059 | 3.1% | 64.3 ms |

### SmartDoc by background

| Background | M1 | M2 | M3 | M4 |
|---|---:|---:|---:|---:|
| 01 | 0.861 | 0.910 | 0.991 | 0.985 |
| 02 | 0.733 | 0.880 | 0.986 | 0.979 |
| 03 | 0.921 | 0.938 | 0.993 | 0.986 |
| 04 (low contrast) | 0.899 | **0.547** | 0.988 | 0.817 |
| 05 (low contrast + objects on the page) | **0.197** | **0.120** | 0.939 | 0.949 |

- **Why does M1 look better than M2 here?** M2 is better than M1 on backgrounds 01, 02 and 03. Background 04
  pulls its average down. This is exactly why we break results down by condition.
- **Why does M1 have a worse CE?** On SmartDoc M1 always gives an answer, and when it is wrong, it is very far
  away. M2 more often returns nothing.

### Why does the ranking change on MIDV-500?

- On a plain table M3 is still good (0.862 and 0.797). It drops with a keyboard, a hand, clutter or a partly
  visible card.
- M3 and M4 only saw A4 pages on five desks. A small, shiny card in front of a keyboard, in a **portrait** frame,
  is new to them. Resizing a portrait frame to 384×384 also distorts it in the opposite direction from the
  **landscape** training frames.
- The only thing M2 "knows" is that borders are straight. This is also true for a card.
- The learned methods are **unstable** here: the three M3 seeds range from 0.309 to 0.478. Reporting only one
  seed would be misleading.

### Speed

We timed the whole `predict()` call, including resizing and post-processing: 500 frames, 10 warm-up frames,
median time. We used one CPU thread to be fair and because we do not assume a GPU on the phone. On SmartDoc, M3
gives about +0.2 JI for about 11 times the time of M2. On MIDV-500 the extra time brings no benefit.

---

## 12. Error analysis (Cihangir)

| Category | M1 | M2 | M3 | M4 | What happens |
|---|---:|---:|---:|---:|---|
| Low contrast, SmartDoc | 0.382 | 0.261 | **0.953** | 0.864 | No visible edges → classical methods collapse |
| Clutter, MIDV | 0.078 | **0.761** | 0.189 | 0.189 | The largest shape is not the page → M1 collapses |
| Hand occlusion, MIDV | 0.365 | **0.688** | 0.504 | 0.361 | M1 joins the card with the hand |
| Corners outside the frame, MIDV | 0.259 | **0.375** | 0.213 | 0.102 | All methods are weak |
| Motion blur, SmartDoc | 0.792 | 0.714 | **0.984** | 0.950 | **Not** a problem on its own |

**Each method fails in its own way (MIDV-500).** M1 selects too much (median area 2.49 times the true area). M2
has the right median size (0.99). M3 finds only part of the card (0.39). M4 shrinks inward (0.20).

**Outside the frame:** M2 can place corners outside, but with 50–99% of the page visible its JI is only 0.280.
The two or three visible sides compete with other lines in the scene.

---

## 13. Limitations (say these ourselves)

1. The campus set was not finished, so there are two test sets.
2. The SmartDoc test backgrounds also appear in training.
3. We used 10 of the 50 MIDV-500 types, and all of them are identity documents.
4. Several things change at once on MIDV-500 (document type, background, portrait frames). **We did not test
   their effects separately.** Do not claim one certain cause.
5. Training was short, and time was measured on one machine.
6. If no page is visible, correctly saying "no document" still scores 0.

**Future work:** more varied training data, resizing that keeps the aspect ratio, a **hybrid** of the M3 mask and
the M2 line search, M4 on a padded canvas (for corners outside the frame), and a confidence score.

---

## 14. Likely questions and answers

**Why two classical methods?** M1 is the simple baseline that the guideline requires. M2 is a stronger classical
method. With only M1, "classical methods are weak" could just mean "our baseline was weak". M2 came first on MIDV-500.

**Why is M3 better than M4?** What we measured: higher JI, smaller differences between seeds, and signs of
overfitting in M4. A reasonable explanation is that M3 learns from all page pixels and fits long sides, while M4
depends on four points. We did not prove this with a separate experiment.

**Is M4 ever better?** Yes. It is slightly ahead on background 05 (0.949 against 0.939), about 2.4 times faster,
and less than half the size.

**How do you compare with published work?** LDRNet reports 0.985 and HU-PageScan 0.992. M3 is in the same range
with 0.984. It is not an exact comparison: they were evaluated on all 150 videos, we used 30 test videos.

**Why 384 px?** It balances speed, memory and accuracy. We recover precision with line fitting in M3 and
soft-argmax in M4.

**Would training on MIDV-500 help?** Probably. But then we could not measure what happens on unseen data. We kept
it for testing on purpose.

**Did you tune thresholds on the test set?** No. We used 505 validation frames. The other M2 constants were set by
hand with synthetic images and validation frames.

**Why is there no ± for the classical methods?** They are **deterministic**: the same input always gives the same
output. For them we report **threshold sensitivity** instead.

**Can this be misused?** The method reads no text, but it could help someone copy an identity document without
consent. The data section of the report says this.

**Which one would you use in a real app?** M3 if the input is always an A4 page on a desk, or M4 if speed matters
more. M2 if the input is unknown and there is no new training data. A hybrid is probably the best direction.

---

## 15. Cheat card

- 4 methods, 2 datasets, 3 seeds · test: 5,055 + 3,000 frames
- SmartDoc: **M3 0.984** > M4 0.952 > M1 0.782 > M2 0.767
- MIDV-500: **M2 0.690** > M3 0.414 > M4 0.275 > M1 0.242
- Single thread: 4.3 / 14 / 157 / 64 ms (M1 / M2 / M3 / M4)
- M1 breaks in clutter, M2 in low contrast, M3 and M4 under domain shift
- M3 = mask + line fitting, loss BCE + Dice · M4 = heatmaps + soft-argmax, loss L1 + 0.01 × heatmap

## 16. Glossary

| Term | Simple meaning | Türkçe |
|---|---|---|
| Localization | Finding where the page is | yerelleştirme |
| Rectification | Flattening the page to a top-down view | düzleştirme |
| Homography | A transform that maps one quadrilateral to another | homografi |
| Ground truth | The correct answer given with the data | gerçek değer |
| Baseline | A simple method to compare against | temel yöntem |
| Data leakage | Test information getting into training | veri sızıntısı |
| Domain shift | Test data differs from training data | alan kayması |
| Generalization | Working well on new data | genelleme |
| Overfitting | Learning the training data too closely | aşırı öğrenme |
| Encoder / decoder | Extracts features / builds the output from them | kodlayıcı / çözücü |
| Fine-tuning | Training a pretrained model further for a new task | ince ayar |
| Post-processing | Steps after the network output | son işlem |
| Differentiable | Has a gradient, so a network can learn through it | türevlenebilir |
| Occlusion | Something covers part of the page | kapanma |
| Clutter | Many other objects in the scene | dağınıklık |
| Seed | Number that fixes the randomness of a run | rastgelelik tohumu |

## Test yourself

Answer out loud, in English, without looking:

1. Explain the project in 60 seconds.
2. What would happen if we split the frames randomly?
3. Why soft-argmax and not argmax? What does this choice cause on MIDV-500?
4. How do we get from the M3 mask to 4 corners? Why do we ignore the ends of each side?
5. M1 has a higher SmartDoc JI than M2. Is M1 the better method?
6. Why does the ranking change on MIDV-500? What did we prove, and what is our interpretation?
