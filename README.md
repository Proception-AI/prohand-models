# ProHand Gen2 Power · 2.5 with glove

![Left and right hands wearing the simulated glove](media/gen2.png)

Each hand has 22 degrees of freedom, including two at the wrist. A fitted black knit
glove surface follows the finger, palm and wrist links in MuJoCo. Rigid shapes determine contact.

## Open the example

Open `example/scenes/both_hands_scene.xml` in the MuJoCo desktop app.
Press Space to pause and expand **Joint** on the right to set angles.
To inspect the rigid links, turn off **Skin** in **Visualization** and enable
geom group 4 in **Group enable**. Enable geom group 3 to see the contact shapes.

Each nail cap follows the last joint of its finger and overlaps the edge of the knit.
The white indicator sits below the black clip. The caps, knit and indicator
are visual details. The palm uses a single rigid hull for contact.

### Python viewer

From the repository root, use a Python environment with MuJoCo installed.

```bash
python -m pip install -r example/requirements.txt
python example/hand_viewer.py both
```

On macOS use `mjpython example/hand_viewer.py both`. Select `left` or
`right` for one hand. Move the joint sliders in the viewer to change the pose.
The example holds the selected pose.

## Model files

| Path | Content |
| --- | --- |
| `example/scenes/` | Complete left, right and two-hand MJCF examples |
| `assets/mjcf/` | Convex and capsule hybrid configuration and chain files |
| `assets/urdf/` | Left and right URDFs with rigid link surfaces |
| `assets/meshes/` | Contact hulls and rigid visual surfaces in meters |

Use the configuration and chain files from the same variant together.
The example scenes use convex contact. For capsule hybrid contact, replace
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
