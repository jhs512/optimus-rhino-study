# NB3 rigid-part animation handoff

Source: ../optimus-rhino-study/Optimus-NB3-Study-01.3dm  
SHA-256: 1fc47e684dae6c1ed43d7b2090e9fc76b59ea50ddb21bf2b27b9d8a401c4bdaa

This is a visual design study. The provisional height is 1,730 mm. No mechanical accuracy, clearances, tolerances or range of motion have been established.

## Choose one geometry route

- Import NB3.glb for the complete rest pose and proposed rigid hierarchy. It contains 285 separate named mesh nodes, 14 pivot nodes and a Pelvis root at the world origin. Translations are parent-relative. The GLB uses meters and Y up. A Rhino point (x,y,z) becomes (x,z,-y) / 1000. Expect a 1.730 m height with no extra scaling. Axis directions are stored in node extras in glTF space. Nodes have identity rest rotations. Importers can discard extras.
- For independent pieces, parts/ contains 285 OBJ files with shared NB3.mtl. All vertices use Rhino world coordinates in millimeters, +Z up, -Y forward, +X robot left. Keep their common origin and do not center individual parts. OBJ has no unit metadata or parenting. Use 0.001 scale in a meter scene. guides-mm.obj carries the source lines and center points in that same space. Some importers omit OBJ points or lines.

## Map and assumptions

parts.csv maps mesh names to source names, layers, GUIDs, materials and assigned joints. pivots.csv contains the 14 centers and unit directions in Rhino coordinates. mapping.json retains the 28 original guide records, axis endpoints, object bounds, original material indices and material values. source-meshes.json contains the Rhino tessellation before coordinate conversion. verification.json records counts, assembled bounds (min XYZ then max XYZ), maximum coordinate error and largest per-part bounding-box discrepancy in mm. The issues list flags bounds discrepancies above 0.2 mm.

The source defines one axis per joint. Parenting and which pieces move are inferred. Pelvis carries hips and waist. Waist carries shoulders and neck. Each shoulder carries elbow then wrist. Each hip carries knee then ankle. Neck and waist guides point down. Both sides use +X for limb axes. Endpoint order does not prescribe flexion direction or motion limits.

For an elbow test, rotate L Elbow or R Elbow around its local X axis. Each carries 21 direct parts including the wrist hub and 37 hand pieces under the wrist. The elbow hub, bands and stem stay with the upper arm. Check the scoop against the fixed housing. Check drive rings, heel linkage, ankle pin, patella, waist bellows and conduits before wider movement. Fingers are separate meshes without source pivots and follow the hand as a unit. No skinning, constraints, keyframes or collision validation.

## Export checks and losses

Rhino read 49 meshes and 236 Breps. Triangulation produced 617,074 triangles. All OBJ positions and face indices were compared with the tessellation. Decoded GLB rest positions agreed within 0.000060 mm per coordinate and per-part bounds agreed with Rhino within 0.042 mm. All 14 centers and directions matched the guides. All 285 GLB base colors matched the source after color conversion. Five distinct materials are shared. Gloss and emission appearance are approximate. Brep surfaces, editable analytic geometry, Rhino view settings and layer behavior are not carried into GLB or OBJ. Original assembly overlaps can remain. No Blender import, render or motion test was performed.
