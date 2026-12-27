# Table of Contents

**Before using standalone or embedded ProHand geometry**, [request written permission](mailto:contact@proception.ai)
for your project. Include your name, organization, model version, intended use,
outputs and collaborators. Wait for written approval and accept the
[terms](MESHES-LICENSE). AI use, including access by coding assistants or
other agents, requires separate written approval. Keep the assets out of
automated AI indexing. See the [BSD terms](LICENSE.txt) for code and documentation.

<toc>

[*Last generated: Sun Jul 26 21:46:48 PDT 2026*]
- [**Pro-Models: Professional Hand Simulation Models**](#Pro-Models-Professional-Hand-Simulation-Models)
  - [Overview](#Overview)
  - [Model Structure](#Model-Structure)
  - [Collision Representations](#Collision-Representations)
    - [Convex Hull Representation](#Convex-Hull-Representation)
    - [Capsule Hybrid Representation](#Capsule-Hybrid-Representation)
  - [Isaac Sim (USD)](#Isaac-Sim-USD)
  - [Quick Start](#Quick-Start)
    - [Installation](#Installation)
    - [Running the Example Viewer](#Running-the-Example-Viewer)
  - [Joint Configuration](#Joint-Configuration)
  - [Performance Considerations](#Performance-Considerations)
    - [Mesh Selection](#Mesh-Selection)
    - [Collision Detection](#Collision-Detection)
  - [Contributing](#Contributing)
  - [License](#License)
  - [Citation](#Citation)
  - [Support](#Support)
  - [Related Projects](#Related-Projects)

</toc>


# Pro-Models: Professional Hand Simulation Models

A comprehensive collection of high-fidelity robotic hand simulation models for MuJoCo, featuring the ProHand 1D series (left and right) with multiple collision representations and optimized meshes.

|              Both Hand Example Demo               |
| :-----------------------------------------------: |
| ![Both Hand Model](./example/media/both_hands.png) |

## Overview

This repository contains professional-grade robotic hand models designed for simulation and research applications:

- **ProHand 1D (Left Hand)**: 5-finger anthropomorphic hand on forearm with 20+ degrees of freedom
- **ProHand 1D (Right Hand)**: mirrored counterpart with matching kinematics
- (more versions rolling out ...)

Both models feature:
- **Finger Configuration**: 5 fingers (thumb, index, middle, ring, pinky)
- **Joint Structure**: 20+ degrees of freedom per hand (including 2 DOF wrist)
- **Collision Models**: Convex hull and capsule hybrid representations
- **Mesh Quality**: Both convex and optimized mesh variants
- **Applications**: Research, development, and simulation

## Model Structure

```
assets/
├── meshes/
│   ├── gen_1_D_L/                 # ProHand 1D (Left)
│   └── gen_1_D_R/                 # ProHand 1D (Right)
│       ├── convex/                # Convex hull meshes
│       └── optimized/             # Optimized detailed meshes
├── mjcf/
│   ├── gen_1_D_L/                 # MJCF configuration files
│   └── gen_1_D_R/                 # MJCF configuration files
│       ├── include_ASY__RIGHT_HAND_GEN1D_ON_FOREARM_GEN1D_convex_chain.xml
│       ├── include_ASY__RIGHT_HAND_GEN1D_ON_FOREARM_GEN1D_convex_config.xml
│       ├── include_ASY__RIGHT_HAND_GEN1D_ON_FOREARM_GEN1D_capsule_hybrid_chain.xml
│       └── include_ASY__RIGHT_HAND_GEN1D_ON_FOREARM_GEN1D_capsule_hybrid_config.xml
├── urdf/
│   ├── gen_1_D_L/                 # URDF exports (convex, optimized)
│   └── gen_1_D_R/                 # URDF exports (convex, optimized)
└── usd/
    ├── gen_1_D_L/                 # Isaac Sim / PhysX USD (see Isaac Sim below)
    └── gen_1_D_R/
        ├── gen_1_D_R.usda         # Entry layer — open this one
        └── configuration/         # base / physics / robot / sensor sublayers
```

## Collision Representations

Each hand model provides two collision representation options:

### Convex Hull Representation
- **File Pattern**: `*_convex_*.xml`
- **Advantages**: Fast collision detection, suitable for real-time simulation
- **Use Cases**: Control development, real-time applications

### Capsule Hybrid Representation
- **File Pattern**: `*_capsule_hybrid_*.xml`
- **Advantages**: Faster and simpler collision detection, for contact-rich simulation
- **Use Cases**: Research, fast simulation, contact analysis

## Isaac Sim (USD)

`assets/usd/` holds the same two hands as PhysX-ready USD articulations for
[Isaac Sim](https://developer.nvidia.com/isaac/sim) and Isaac Lab. Each model
is one entry layer plus its `configuration/` sublayers; open the entry layer:

```python
from isaaclab.sim import UsdFileCfg

cfg = UsdFileCfg(usd_path="assets/usd/gen_1_D_R/gen_1_D_R.usda")
```

- **Self-contained** — mesh geometry is embedded in the layers, so nothing
  under `assets/meshes/` is needed and the model can be relocated as a folder.
  Note this makes the layers subject to the mesh license (see
  [License](#license)).
- **Single free-floating articulation root** with per-joint drive gains and
  rest-overlap self-collision filters already applied, so it loads and
  simulates without further fix-up.
- **Variant sets** — `Physics` (`PhysX` / `None`) and `Sensor` (`Sensors` /
  `None`); the defaults are `PhysX` and `Sensors`.
- **Collision geometry** is a reduced convex-hull set, chosen for solver
  stability rather than fidelity, and is coarser than the `convex` meshes under
  `assets/meshes/`. For capsule-hybrid collisions, use the MJCF models.

## Quick Start

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd pro-models

# Install dependencies
pip install -r example/requirements.txt
```

### Running the Example Viewer

The repo ships with a [`justfile`](./justfile) for convenience. With [`just`](https://github.com/casey/just) installed:

```bash
just show_left_hand     # ProHand 1D (left)
just show_right_hand    # ProHand 1D (right)
just show_both_hands    # Both hands side-by-side
```

Or invoke the viewer directly:

```bash
# Linux
python3 example/hand_viewer.py {left|right|both}

# macOS (MuJoCo's passive viewer requires mjpython on macOS)
mjpython example/hand_viewer.py {left|right|both}
```

See [`example/README.md`](./example/README.md) for more details.

## Joint Configuration

Both hands feature similar joint structures:
- **Wrist**: 2 DOF (yaw, pitch)
- **Thumb**: 4 DOF (metacarpal, proximal, distal, trapezium)
- **Fingers**: 4 DOF each (metacarpal, proximal, middle, distal)

## Performance Considerations

### Mesh Selection
- **Convex Meshes**: ~50% faster simulation, suitable for real-time applications
- **Optimized Meshes**: Better visual quality, recommended for research and analysis

### Collision Detection
- **Convex Hull**: Fastest collision detection, good for control development
- **Capsule Hybrid**: More accurate contact modeling, better for research

## Contributing

We welcome contributions to improve the models, add new features, or enhance documentation. Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

Code and model descriptions use the [BSD 3-Clause License](LICENSE.txt).
The [mesh license](MESHES-LICENSE) covers standalone and embedded geometry,
including the geometry in USDA layers.

## Citation

If you use these models in your research, please cite:

```bibtex
@misc{pro_models_2025,
  title={Pro-Models: Proception Inc. Simulation Models for MuJoCo},
  author={Proception Inc., Jianxiang Xu, etc.},
  year={2025},
  url={https://github.com/Proception-AI/pro-models}
}
```

## Support

If you have questions, encounter issues, or would like to request a feature, feel free to open a GitHub issue.

## Related Projects

- **ProHand Gen1** — the physical hand these models represent. Product page: [proception.ai/product/pro-hand/gen1](https://www.proception.ai/product/pro-hand/gen1)

<eof>

---
[*> Back To Top <*](#Table-of-Contents) | Rights Reserved @ Proception AI, Inc. 2024-2025
</eof>
