# NB3 / Left elbow motion study

Open NB3-Elbow.blend in Blender 5.3.1. Select the L Elbow empty to edit its X rotation. NB3-Elbow.mp4 is a silent 4-second preview. Rest.png, Peak.png and Return.png correspond to frames 1, 48 and 96.

## Source and pose

The model comes from ../optimus-nb3-animation-export/NB3.glb, with mapping.json and pivots.csv from the same package. The Rhino source is ../optimus-rhino-study/Optimus-NB3-Study-01.3dm. Only the exported meshes were imported. No video reference or image warping was used.

Blender coordinates are meters, Z up and -Y forward. The Rhino dimensions are millimeters. Overall height is provisionally 1.730 m. All 285 named meshes, material assignments, triangle counts and parents matched the mapping. Rest bounding boxes agreed with the Rhino records to 0.042 mm per coordinate. The 14 guide positions and directions were checked after converting the GLB axes. The largest center difference was under 0.00013 mm.

## Movement

The left elbow is at (252.502, 64.929, 1105.238) mm. Its guide runs along +X. Negative rotation around X raises the forearm toward -Y. The wrist moves approximately 179 mm forward and 218 mm up. Rotation is relative to the supplied rest pose.

Frames 1–10 hold at rest, 10–45 ease to -70 degrees, 45–52 hold, 52–87 ease back, and 87–96 hold at rest. Only the elbow empty is keyed. The 21 direct moving parts and 37 wrist and hand parts are rigid. The other 227 parts remain stationary. No mesh deformation, shape keys or skinning. The hub, bands and upper stem stay on the upper arm. The scoop and ulna follow the forearm. These assignments are provisional. The fingers have no independent pivots.

## Render

Cycles, 18 maximum samples, adaptive sampling, denoising, four light bounces, AgX Medium High Contrast. Fixed 82 mm perspective lens at 62 degrees from the front with a slight downward angle. Four area lights, a curved studio floor and camera-mounted prototype label. Visor roughness, cyan emission and the metallic finish on gray parts were adjusted for this shot. The framing favors separation of the hand from the torso.

960 × 1200 portrait, 24 fps, 96 frames. H.264, CRF 16, yuv420p, no audio. The frame sequence reuses 36 distinct rendered poses for the holds and reverse movement. The saved project contains the full editable animation. The two halves of the keyed motion agree within 0.000014 degrees on reversal.

## Checks and limits

checks.json records nine pose samples, normalized camera margins, and mesh comparisons. timeline.json records all 96 angles and the maximum absolute matrix element difference from expected rigid transforms (under 0.000001). intersections.json records moving-versus-fixed triangle overlaps for all 36 distinct poses.

The clearance check failed. Fourteen moving/fixed mesh pairs already overlap inside the elbow assembly at rest. An additional pair intersects from frame 20 through the peak and into the return (ulna and elbow band 643). No additional hand or torso intersections were detected. No parts were removed or reshaped to hide contact. Triangle overlap tests cannot rule out full containment or contact between sampled poses. Motion limits, structural fit, cable movement and actuator travel have not been established. This is a visual prototype only.

The frames directory holds the sequence. The work directory contains earlier camera tests. The Python files record scene construction, rendering and checks. They are not required to play the video or edit the Blender scene.
