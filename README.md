# ProHand Models

**Before using standalone or embedded ProHand geometry**, [request written permission](mailto:contact@proception.ai)
for your project. Include your name, organization, model version, intended use,
outputs and collaborators. Wait for written approval and accept the
[terms](MESHES-LICENSE). AI use, including access by coding assistants or
other agents, requires separate written approval. Keep the assets out of
automated AI indexing. See the [BSD terms](LICENSE.txt) for code and documentation.

Choose the model branch for your hand. This page lists the available lines.
Each model branch includes simulation files and a viewer.
The Gen 2.5 MuJoCo examples include two 22-joint hands with fitted knit gloves,
nail caps and white forearm indicators.

| ProHand Gen1.D | ProHand Gen2 Power · 2.5 with glove |
| :---: | :---: |
| ![ProHand Gen1.D](media/gen1.png) | ![Left and right ProHand Gen2 Power with gloves](media/gen2.png) |
| [`release/gen1`](https://github.com/Proception-AI/prohand-models/tree/release/gen1) | [`release/gen2.5-w-glove`](https://github.com/Proception-AI/prohand-models/tree/release/gen2.5-w-glove) |
| MJCF, URDF, USD | MJCF, URDF |

## Get the model

```bash
git clone --branch release/gen2.5-w-glove --single-branch https://github.com/Proception-AI/prohand-models.git
```

For Gen1.D, use `--branch release/gen1`. See the [ProHand SDK](https://github.com/Proception-AI/prohand-sdk) for device control.

## License and support

The code and model descriptions use the [BSD 3-Clause License](LICENSE.txt).
The geometry has a separate [mesh license](MESHES-LICENSE).

[Report an issue](https://github.com/Proception-AI/prohand-models/issues) or contact support@proception.ai.
