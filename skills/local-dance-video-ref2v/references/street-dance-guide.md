# Street Dance / Hip-Hop Guide

Use this guide whenever the user selects **Street dance / Hip-hop** (or any street-dance sub-style) in step 2, or when the user's description/reference video is street-dance flavored. It gives the vocabulary to analyze a reference video, choreograph, and write accurate ref2v prompts.

## Main street-dance styles (sub-genres)

- **Hip-hop (freestyle / new style)** — the umbrella street style: bouncy, groovy, relaxed but sharp. Built on bounces, rocks, isolations, and swagger. Most "street dance" requests map here.
- **Popping** — sudden muscle contractions ("pops"/"hits") that create a jerky, stop-motion effect. Includes robot, waving, tutting, gliding, vibrating, slow-motion effects.
- **Locking** — fast explosive moves that suddenly freeze into a held pose ("lock"), often with big exaggerated arm movements, points, and a playful vibe.
- **Breaking (breakdance)** — acrobatic and floor-based: top rock (standing footwork), downrock (floor work), freezes (held poses), power moves (windmills, flares).
- **House** — fast, loose, groovy footwork with glides and jacking; more fluid and continuous.
- **Krump** — aggressive, high-energy, sharp chest pops and arm swings; intense facial expression.
- **Turfing / jookin / jerkin** — newer regional styles; turfing mixes mime-like storytelling with glides and waves.

## Core moves and terms (use these names in analysis and prompts)

- **Bounce** — rhythmic up-and-down body bounce on the beat (the foundation of hip-hop groove).
- **Rock** — side-to-side weight shift with the hips, staying low and groovy.
- **Groove** — relaxed, continuous rhythmic body movement; the "feel" of street dance.
- **Isolation** — moving one body part (chest, shoulder, head, hips) independently.
- **Chest pop / chest isolation** — sharp in-and-out chest movement on the beat.
- **Shoulder roll / shoulder shimmy** — rolling or quick vibrating shoulders.
- **Head nod / head bob** — rhythmic head movement, often on the off-beat.
- **Wave / body wave / snake** — a fluid ripple traveling through the body (head → chest → hips, or through the arms).
- **Pop / hit** — sudden muscle contraction creating a sharp jerk (popping style).
- **Lock / freeze** — stopping abruptly into a held pose, then moving again (locking style).
- **Tutting** — geometric 90-degree-angle shapes made with arms, hands, and fingers.
- **Glide** — sliding the feet to create the illusion of floating across the floor.
- **Two-step** — basic side-to-side footwork pattern.
- **Kick ball change** — kick followed by a quick weight transfer; snappy.
- **Grapevine** — traveling side-step footwork pattern.
- **Heel-toe** — alternating heel and toe taps with a bounce.
- **K-walk** — jerky bounce-forward footwork with a "cool" vibe.
- **Swagg bounce** — laidback, confident side-to-side rock.
- **Top rock** — standing footwork that opens a breaking routine.
- **Downrock** — floor work on hands and feet (breaking).
- **Power moves** — explosive acrobatic moves (windmill, flare) (breaking).
- **Uprock** — upright intricate foot shuffles with robotic/tutting elements.

## Signature breaking moves (name → what it looks like)

Breaking is structured as **Toprock → (Godown/drop) → Footwork/Downrock → Freeze/Powermove**. Use these exact names and understand the setup/exit each needs:

- **Toprock** — standing warm-up footwork that opens a set: indian step, cross step, kick ball change, salsa step, 2-step, criss cross, uprock. Low-impact, rhythmic, upright. **Transition:** ends by stepping into a drop/godown (bend, squat, knee drop) before going to the floor.
- **Godown / drop** — the moves that bring you from toprock down to the floor (knee drop, coin drop, baby drop, corkscrew). Acts as the **connector** between standing and floor phases.
- **Footwork / downrock** — floor work on hands + feet:
  - **6-step** — the foundation: body supported on hands while legs walk in a circle around it.
  - **3-step, 4-step, CC's, kick-outs** — variations of circular leg-walking / scissoring on the hands.
  - **Backrock** — lying/rolling on the back with legs cycling.
- **Freezes** — acrobatic held poses that stop the momentum for a beat (a "hold"):
  - **Baby freeze / chair freeze / turtle freeze / air chair / hollowback** — classic balance holds.
  - **Headstand / handstand freeze** — balancing upright on the head or hands.
  - **One-hand freeze / one-hand handstand (单手撑地)** — balancing the body on a single arm (elbow or straight arm), legs up/tucked; a signature "hold" that reads as power + control.
- **Power moves** — continuous rotational/acrobatic tricks where the body spins on hands/head/back/shoulders:
  - **Windmill** — rolling over the torso in a circular motion, legs spread in a V-shape in the air.
  - **Flare (Thomas flare)** — swinging the legs through the air while the torso balances between the arms.
  - **Airflare** — flare performed with the body airborne off the hands.
  - **Backspin** — spinning on the back.
  - **Swipe** — a whip-like hand-to-hand flip on the floor.
  - **Headspin (头转)** — spinning the body on top of the head (helmet/freeze support).
  - **1990 / 2000 / hand spins** — spinning on one or two hands.
  - **Jackhammer / crickets / turtles** — fast hand-hopping in a balance hold.
- **Moonwalk / backslide (太空步)** — gliding the feet to fake forward motion while actually moving backward; from popping/gliding vocabulary (the backslide is the true moonwalk).

## Signature popping moves (mechanical / robot / stop-motion)

For "模拟机械卡顿动作" (mechanical, jerky, stop-motion robot feel):

- **Hit / pop** — sudden muscle flex on a beat; the base of the mechanical look.
- **Robot / animation** — moving like a mannequin with stiff, articulated joints (elbows/neck/wrists locking at 90°).
- **Dime stop** — moving steadily then stopping to a clean, dead halt ("stopping on a dime") with no shake or reverb.
- **Ticking** — small, repeated, jerky micro-stops that make movement look segmented/choppy.
- **Waving / body wave** — a fluid ripple passing through the arms/torso (contrast against the jerky hits).
- **Gliding / floating / sliding** — feet slide smoothly while the body stays level.
- **Tutting** — geometric 90°-angle arm/hand shapes.
- **Slow-motion / vibrating** — decelerated moves or rapid small vibration.

## Move transition timing — ALWAYS compute this (avoids overlap/warping)

Ref2v generates real body movement, so **every move needs time to get into, perform, and get out of it**. Choreograph a time budget per move and always leave a **transition beat** between distinct body positions — otherwise the generated frame will show the character **overlapping, ghosting, twisting, or morphing between two poses**.

Budget rule — each move = **setup (enter) + execution + exit (recover)**:

- **Toprock / footwork (6-step etc.):** ~0.5–1s per step pattern; low transition cost, can chain smoothly.
- **Freeze (held pose) / one-hand freeze:** needs ~0.5–1s to **enter** the pose and ~0.5s to **exit**; hold the pose itself ~0.5–1s. Do not jump straight from a running footwork into a freeze without a settle beat.
- **Godown / drop:** ~0.5–1s; the mandatory connector between standing and floor phases.
- **Windmill:** ~1–2s per rotation; needs a **start** (from a freeze/stab) and an **exit** (back to a freeze or freeze-stab). Never enter a windmill directly out of standing footwork — insert a drop + stab beat first.
- **Flare / airflare:** ~1–2s per swing; requires a support-then-swing sequence.
- **Backspin:** ~1–2s; needs a kick-to-lay entry and a roll-out exit.
- **Headspin:** ~2–4s per sequence; needs a freeze/handstand entry and a controlled exit.
- **Moonwalk / gliding:** ~1s per slide, easy to chain continuously.
- **Robot / dime-stop / ticking:** each mechanical segment ~0.5–1s with clear held stops between.

Choreography rules to avoid overlap/warping:
1. **One move at a time in the description** — describe the sequence as move → transition → move, never imply two poses simultaneously.
2. **Never chain two high-momentum power moves back-to-back** (e.g. windmill→flare) without an intervening freeze/stab/step as the connector.
3. **Leave an explicit transition beat** between a standing move and a floor move (drop), and between a floor move and a standing move (rise).
4. **Fit the sum to the beat/segment** — total (setup+execution+exit) of all moves must fit the segment length; if it overflows, drop or merge a move rather than speeding the body unnaturally.
5. **In the prompt, add a guard phrase** such as "natural human limb transitions, clean pose-to-pose, no limb overlap or distortion" at the end.

## Texture mapping (for the movement-texture choice)

- **Sharp / staccato** → popping hits, locking freezes, tutting angles, chest pops, isolations, crisp stops on the beat, dime stops, ticking.
- **Fluid / flowing** → body waves, glides, house footwork, boogaloo rolls, continuous momentum, moonwalk slides.

## Energy and attitude

- Street dance is usually **high-energy but relaxed** — "swag": confident, loose, never stiff.
- Common vibe words for prompts: bouncy, groovy, laidback, sharp, explosive, playful, confident, cool.
- Facial expression: confident smirk, focused stare, playful grin; eye contact with the camera is a signature street-dance element.

## Prompt-writing tips for street dance

- Name the sub-style when known (e.g., "popping", "locking", "breaking", "hip-hop freestyle") — it changes the moves.
- Itemize moves with body part + direction + range, e.g. "chest pop on beat 1, right-arm wave 0-2s, two-step left-right, freeze into a low pose".
- For breaking, write the set in phases: "toprock 0-2s → drop → 6-step footwork 2-4s → stab freeze → windmill 4-6s → one-hand freeze hold".
- Always include **transition beats** and the natural-limb guard phrase (see timing section).
- Keep the bounce/groove in every prompt: "constant bouncy groove, weight shifting on every beat".
- For sharp styles add "crisp isolations, hits on the beat, no dead air"; for fluid styles add "continuous wave-like transitions, momentum carries through".
