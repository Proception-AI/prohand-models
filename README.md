# ProHand Gen2 Power · 2.5 with glove

**Before using standalone or embedded ProHand geometry**, [request written permission](mailto:contact@proception.ai)
for your project. Include your name, organization, model version, intended use,
outputs and collaborators. Wait for written approval and accept the
[terms](MESHES-LICENSE). AI use, including access by coding assistants or
other agents, requires separate written approval. Keep the assets out of
automated AI indexing. See the [BSD terms](LICENSE.txt) for code and documentation.

![Left and right hands wearing the simulated glove](media/gen2.png)

Each hand has 22 degrees of freedom, including two at the wrist. A fitted black knit
glove surface follows the finger, palm and wrist links in MuJoCo. Rigid shapes determine contact.

## Choose a contact model

Start with **Standard** for joint motion. Use **Manipulation** to test how an
object seats across the palm. Both examples use the same 22 joints per hand,
finger contact shapes, masses, wrist cameras and glove. Both use rigid contact.

| Standard | Manipulation |
| :---: | :---: |
| ![One teal palm hull on the right hand](media/standard.png) | ![Four adjacent palm hulls on the same right hand](media/manipulation.png) |
| One palm hull | Four palm hulls |
| [Left](example/scenes/left_hand_scene.xml) · [Right](example/scenes/right_hand_scene.xml) · [Both](example/scenes/both_hands_scene.xml) | [Left](example/scenes/left_hand_manipulation.xml) · [Right](example/scenes/right_hand_manipulation.xml) · [Both](example/scenes/both_hands_manipulation.xml) |

The images show only collision geometry. Color identifies each palm hull.
The four sections follow the palm contour more closely and can generate
multiple contacts at a boundary. The glove looks the same in both models.

### Right palm comparison

| Measurement | Standard | Manipulation |
| --- | ---: | ---: |
| Palm collision volume | 214.4 cm³ | 171.4 cm³ |
| Probe paths that reach the palm | 230 of 240 | 230 of 240 |
| Median time per unloaded step | 8.24 µs | 8.43 µs |

A sphere with a 5 mm radius traveled **0.67 mm farther** before touching
the palm in Manipulation on the median shared path. The 90th percentile was
2.25 mm. The test approaches the open palm on a 5 mm grid and excludes the
fingers. It measures geometric clearance. Neither model simulates pad
compression or predicts grip quality.

Run [the scene and probe checks](example/check_models.py) with
`python example/check_models.py`. Timing is a separate local measurement
with MuJoCo 4.2.0, using 11 runs of 500 steps on the right hand without
rendering or a grasped object. Speed depends on hardware and active contacts.

## Open the example

Open `example/scenes/both_hands_scene.xml` in the MuJoCo desktop app.
Press Space to pause and expand **Joint** on the right to set angles.
To inspect the rigid links, turn off **Skin** in **Visualization** and enable
geom group 4 in **Group enable**. Enable geom group 3 to see the contact shapes.

Each nail cap follows the last joint of its finger and overlaps the edge of the knit.
The white indicator sits below the black clip. The caps, knit and indicator
are visual details.

### Python viewer

From the repository root, use a Python environment with MuJoCo installed.

```bash
python -m pip install -r example/requirements.txt
python example/hand_viewer.py both
python example/hand_viewer.py right --variant manipulation
```

On macOS use `mjpython example/hand_viewer.py both`. Select `left` or
`right` for one hand. Move the joint sliders in the viewer to change the pose.
The example holds the selected pose.

## Model files

| Path | Content |
| --- | --- |
| `example/scenes/` | Complete left, right and two-hand MJCF examples |
| `assets/mjcf/` | Standard (convex), manipulation and capsule hybrid configuration and chain files |
| `assets/urdf/` | Left and right URDFs with rigid link surfaces |
| `assets/meshes/` | Contact hulls and rigid visual surfaces in meters |

Use the configuration and chain files from the same variant together.
For the capsule hybrid option, start from a Standard scene and replace
`_convex_` with `_capsule_hybrid_` in both include paths for each hand.

The glove is a visual skin. It follows joint motion and does not change
the contact forces. URDF viewers display separate links. The optimized hand links use closed
surfaces joined from convex sections. The forearm retains the camera housing.

## License and support

Code and model descriptions use the [BSD 3-Clause License](LICENSE.txt).
The [mesh license](MESHES-LICENSE) covers the geometry, including embedded surfaces.
See [CITATION.cff](CITATION.cff) for citation details.

[ProHand SDK](https://github.com/Proception-AI/prohand-sdk/tree/release/gen2) ·
[Model index](https://github.com/Proception-AI/prohand-models/tree/main) ·
support@proception.ai
