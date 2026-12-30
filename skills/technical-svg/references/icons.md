# Icon and hardware construction

## Icon families

Start with the distinguishing silhouette. Sketch all family members on a shared grid before adding detail. A useful starting point for a 24-unit box is a 2-unit inset and 1.75-unit strokes with round caps. Give horizontal and vertical lines crisp pixel alignment at the main size. Let circular shapes overshoot a flat peer slightly if they appear smaller.

Use compound paths, arcs and simple primitives. Prefer a few continuous paths over many adjacent fragments. Ensure holes show the actual background. Test a filled variant on both light and dark surfaces. Avoid letters, emoji, icon fonts and tiny decorative details unless lettering carries essential meaning.

In [tools.svg](examples/tools.svg) the three silhouettes use the same stroke and accent, with different amounts of negative space. Compare visual weight at 16, 24 and 32 px per icon. If strokes merge, redraw a simpler small size. Scaling the entire sample row to 16 px would test the wrong thing.

For delivery, keep each reusable glyph in its own viewBox or use the project's sprite system. If inserting several SVGs inline, namespace IDs and fragment references. For icon-only buttons, put the action name on the control. When an adjacent label already conveys the action, hide the glyph from assistive technology.

Test a [symbol family](examples/camera-icons.svg) on its [actual controls](examples/camera-controls.svg). Reuse the silhouettes on the device and in the key. Check fine details such as the iris blades against the button fill at the smallest size.

## Preview an inline glyph

The [download glyph](examples/download.svg) uses `currentColor`. Embed its SVG markup inside a button labeled “Download” and keep the glyph hidden from assistive technology. Check the actual button in both themes. An external image has its own color context.

For a quick approximation, supply the two host colors. The preview sets a fallback `color` on in-memory copies and leaves explicit root colors in place. This does not reproduce host selectors, inherited variables or sprite styling.

```sh
python3 "$SKILL_DIR/scripts/preview-svg.py" "$SKILL_DIR/references/examples/download.svg" \
  --widths 16 24 32 --current-color '#18293c' '#edf3fa' --out "$(mktemp -d)"
```

For a sprite, inspect a real `use` instance. To isolate a glyph from the tools row, make a temporary copy with the original styles and shared group, retain just one glyph, remove its placement transform and set the root to a 24 × 24 viewBox and dimensions.

## Hardware illustrations

Read the physical layout from the supplied device, photos or specifications. Preserve the ordering, proportions and count of controls. Keep a consistent projection. Use a base, inset and top face with a small vertical offset for depth. Place each symbol by visible mass and align the label baselines.

[Keypad](examples/uwu-layout.svg) keeps the case neutral and separates the auxiliary buttons by shape and color. Its platform marks are specific to that device setup. Reuse the spacing and construction principles for other equipment. Verify every depicted control against the key map.

In the [transport controller](examples/transport-controller.svg), align each key, leader and action on one vertical axis. Trace the connector separately from the controls. Preserve the device’s physical ordering and use the symbols that match its bindings.

For a [matrix display](examples/led-matrix.svg), align the row and column pointers with the cell centers. Merge the selection bands into one outline so the crossing stays clear. Here only R2–C3 carries rays and an ON label. Check the other cells along both bands remain off.

The [exploded drive](examples/drive-exploded.svg) shows how the cover, board and base align. Use the same projection for every layer and check the mounting holes. The [orthographic parts view](examples/drive-parts.svg) makes individual outlines and connector positions easier to compare. Keep the same components and labeling order in both views.

For rotating parts, lay out the [gear pair face on](examples/gear-reduction.svg) before drawing the [angled shafts](examples/gear-shafts.svg). Space the centers by the sum of the pitch radii and turn one gear so its teeth meet gaps in the other. Check the opposing arrows on these external gears. Here 12 teeth at two turns per second and 24 teeth at one turn per second both pass 24 teeth per second at the mesh. Use the actual counts and rates for a new mechanism.

## Sections and motion

- In the [flange plan](examples/flange-plan.svg), generate the holes from one center, pitch radius and angular increment. Use center marks and a distinct construction circle. Carry those centers into the [oblique flange](examples/flange-oblique.svg) before adding depth. Place dimension leaders on the actual feature. A projected ellipse still describes a circular bore.
- In the [via section](examples/via-section.svg), align the cutting line with the drill and show the walls on both sides of the opening. Hatch only the material being sectioned. The [exploded copper](examples/via-exploded.svg) omits the insulating core to expose the conducting path. Keep the bore open through each pad.
- For the [in-line slider-crank](examples/slider-crank.svg), measure angle from full extension and travel from full retraction. With crank radius r and rod length L, the pin distance along the axis is `r cos θ + √(L² − (r sin θ)²)`. Subtract `L − r` for travel. Use that distance for each pose and the same calculation for the curve. Verify rod length throughout and compare the quarter turn with half the stroke. Here 16.6 mm differs visibly from 20 mm.
- In the [counterbore section](examples/counterbore-section.svg), stop the wide cut at the seat. Show the shoulder as one continuous ring in the [cutaway and plan](examples/counterbore-cutaway.svg). Check recess depth plus remaining thickness against the whole part.
- For a [circular cam with a flat follower](examples/eccentric-cam.svg), fix the shaft and move the disk center around it. Place the follower against the top of the disk. With constant contact and angle measured from minimum lift, lift is `offset × (1 − cos θ)`. Align the poses with the plot and check both quarter turns on either side of maximum lift.

## Joints and assemblies

- In the [two-link arm](examples/robot-arm.svg), measure the shoulder from the horizontal and the elbow relative to the first link. Add the signed joint angles to find the second link’s absolute heading. Verify the tip coordinates in both poses before placing angle arrows.
- Compare a [bearing face](examples/bearing-face.svg) with its [exploded assembly](examples/bearing-exploded.svg). Keep one center and generate the cage pockets and balls from the same angles. Project their centers together. The rings appear elliptical while each spherical ball retains a circular silhouette in an orthographic view.
- For an [open belt](examples/belt-drive.svg), draw external tangents to the pitch circles. Check [rim travel](examples/belt-travel.svg) by multiplying each pitch circumference by its turns over the same interval. With no slip both distances agree.
- Place airflow arrows inside the [heat sink channels](examples/heat-sink.svg). Check the width in the [end view](examples/fin-spacing.svg) by summing fin thicknesses and internal gaps. Add outer margins only if the base extends beyond the fins.

## Force, travel and measurement

- Count the strands supporting the moving part of the [pulley](examples/pulley-forces.svg). In the [travel view](examples/pulley-travel.svg), keep the anchor fixed and check that the two shortening runs account for the free end’s travel.
- Draw [wheel paths](examples/wheel-paths.svg) about one instantaneous center of rotation. Plot [speed](examples/wheel-speeds.svg) against distance from that center. For rolling without slip, divide each wheel speed by its radius of travel and compare the angular rates.
- Measure [lever arms](examples/lever-balance.svg) perpendicular to each force from the same pivot. For [moment areas](examples/moment-areas.svg), use one unit of force per row and distance per column. Indicate the sense of rotation separately.
- In a [vernier](examples/vernier.svg), derive both sets of ticks from the same length unit. The [detail](examples/vernier-detail.svg) expands both pitches equally. Verify the zero offset and coincidence independently.
- In an [ideal hydraulic lift](examples/hydraulic-lift.svg), compare force divided by area at equal pressure. For [displacement](examples/piston-volume.svg), make each cell stand for equal volume. Convert the stroke to the same length unit used for the piston area.
- Use the guided plate in [parallel springs](examples/parallel-springs.svg) to show equal extension. On the [force plot](examples/spring-forces.svg), add the two forces at the same extension and compare the sum with the total load.

## Orientation and indexing

- In the [seven-segment display](examples/seven-segment.svg), label bars at their physical positions. In the [mask](examples/segment-mask.svg), order them by bit and sum only the lit weights. Check polarity and the decimal point for a different driver.
- Keep both [connector faces](examples/connector-faces.svg) keyed upward. Looking into opposite faces reverses left and right. Follow a numbered off-center pin to check the reflection.
- In the [robot grid](examples/robot-coordinates.svg), locate the local origin on the chassis. Move along the heading first, then turn to the robot’s left. Verify the resulting location against the world axes.
- In the [rack and pinion](examples/rack-pinion.svg), keep a witness mark on one tooth. Compare the number of teeth passing the contact with [travel](examples/rack-travel.svg) measured in rack pitches.
- Keep the supports fixed in the [lead screw](examples/lead-screw.svg). Each revolution in the [unwrapped view](examples/screw-lead.svg) gains one lead. Here one start makes the lead equal to the pitch. Multiply pitch by the number of starts for other screws.
- For a [board header](examples/header-faces.svg), mark pin 1 and identify the flip axis. Follow an off-center contact through the [pin row](examples/header-pins.svg) and verify the neighboring numbers from both sides.

## Machines and close-ups

- Follow the [hairspring](examples/watch-balance.svg) to its inner end. In the [exploded balance](examples/balance-exploded.svg), project the coils and rim onto parallel planes. Keep the collet bore on the staff axis as the parts separate.
- For a [roller chain](examples/roller-chain.svg), align pin centers across both views. In a [pin assembly](examples/chain-pins.svg), keep the pin, bushing and roller concentric. Check that both pins meet the holes in the cover plate.
- In the [hub section](examples/keyed-hub.svg), let the key straddle the shaft boundary. In the [exposed seat](examples/shaft-keyseat.svg), carry the same width along the shaft. Dimension the true section and project the key and slot together.
- Keep the [wrench handle](examples/adjustable-wrench.svg) continuous with its fixed jaw. In the [detail](examples/wrench-jaws.svg), carry the movable jaw’s color into the rack. Draw the sliding arrow parallel to the guide.
- Draw the back of each [spring turn](examples/coilover.svg) before the damper and the front after it. In the [axial cut](examples/damper-section.svg), intersect each turn with the cutting plane. Stagger the two rows of wire sections to show the helix.
- In the [pump casing](examples/pump-volute.svg), follow the widening passage to the outlet. Keep the [cover inlet](examples/pump-impeller.svg) centered over the impeller eye. Check vane curvature against the rotation direction from the stated viewpoint.
- Build the [radial engine](examples/radial-engine.svg) by rotating a single cylinder around the crankcase at equal intervals. Keep the [enlarged section](examples/cylinder-section.svg) oriented like the top cylinder. Leave the bore clear of hatching.
- Follow the pins from the [excavator boom](examples/excavator.svg) through the linkage. Turn the [bucket](examples/excavator-bucket.svg) until the mounting lugs and the teeth separate. Count teeth along the inclined edge, including the ends.
- Use the [tower](examples/offshore-turbine.svg) to locate the [nacelle](examples/turbine-nacelle.svg). Carry the tower axis into the yaw ring. Follow the hub through the bearing to the gearbox. This example assumes a geared drivetrain.
- For a [bascule bridge](examples/bascule-bridge.svg), rotate the span and counterweight as one rigid group around the trunnion. Verify that the long arm rises while the short arm drops. Keep the river, far abutment and pier stationary.

## Contact and clearance

- Follow the slit on a [pen nib](examples/pen-nib.svg) to the ink stroke. In the [separated view](examples/pen-feed.svg), align the slit with the feed channel and let the point extend beyond the feed.
- Compare the outer edge of a [retaining ring](examples/retaining-ring.svg) with the bore of the collar. Cut through the [groove](examples/ring-groove.svg) away from the split to show how much of the ring catches the collar.
- Turn the lever and bore of the [ball valve](examples/valve-positions.svg) together. In the [open section](examples/ball-valve-section.svg), trace a straight passage through both seats. Check the actual handle orientation for a different valve.
- In the [iris](examples/camera-iris.svg) follow one blade from pivot to opening. When comparing [effective diameters](examples/aperture-diameters.svg), hold focal length fixed and measure across the same pair of flats. Doubling the f-number halves the diameter.
- Locate the caliper on the [swept track](examples/disc-brake.svg). Compare [both pad gaps](examples/brake-clearance.svg) at the same scale. This caliper has opposed pistons. Check which parts slide before drawing another design.
- Mark each jaw contact on the [chuck face](examples/chuck-face.svg) before projecting the [jaw guides](examples/chuck-jaws.svg). In this three-jaw model the guides are 120° apart in the face plane. Their projected angles change with the view.
- Use the tip circle in the [propeller view](examples/propeller.svg) to check clearance under the hull. Reuse the [stern geometry](examples/stern-detail.svg) at a larger scale and check the order of the shaft tube, hub, nut and rudder.
- Isolate one stage of the [scissor lift](examples/scissor-lift.svg). In [both poses](examples/scissor-travel.svg) the pin bisects both arms. Check that the squared span plus the squared rise equals the squared arm length.
- Use the [bogie profile](examples/rail-bogie.svg) to trace the load to the axles. Look along the track to check both [wheel contacts](examples/wheelset.svg). The treads meet the rail heads and the flanges extend below them on the inside.
- Separate [trolley travel](examples/tower-crane.svg) from [slewing](examples/crane-sweep.svg). Check the hook radius at the end of the straight move against the start of its arc. The tip of the jib follows a larger circle.

## Vehicles and interiors

- Start with the axle centers in the [coupe elevation](examples/coupe-elevation.svg). Project them through the wheel arches. In the [plan](examples/coupe-plan.svg), use the same coordinates for the frame holes and battery mounts before separating the layers. The rear motor and eight modules belong to this example.
- Name the side from the vehicle’s point of view. The inlet behind the [hatchback’s left rear wheel](examples/charging-side.svg) appears on the right of the page in profile and on the left [from behind](examples/charging-rear.svg). Follow the plug to the same physical panel in both views.
- Use the steering column and center stack to align the [instrument panel](examples/dashboard.svg) with the [seat layout](examples/cabin-plan.svg). Check which side the driver occupies before placing the wheel, dials and passenger grab bar. The separate 4WD lever is specific to this cabin.
