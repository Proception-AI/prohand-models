"""Check the example scenes and compare palm contact with a 5 mm radius sphere."""

from pathlib import Path

import mujoco as mj
import numpy as np

SCENES = Path(__file__).parent / "scenes"


def probe(path):
    spec = mj.MjSpec.from_file(str(path))
    spec.worldbody.add_geom(
        name="probe",
        type=mj.mjtGeom.mjGEOM_SPHERE,
        size=[0.005, 0, 0],
        contype=0,
        conaffinity=0,
    )
    model = spec.compile()
    data = mj.MjData(model)
    mj.mj_forward(model, data)
    sphere = model.geom("probe").id
    palm = [i for i in range(model.ngeom) if "palm/collision" in model.geom(i).name]
    hits = []
    for y in range(-35, 36, 5):
        for z in range(260, 336, 5):
            x = 0.070
            for _ in range(200):
                data.geom_xpos[sphere] = [x, y / 1000, z / 1000]
                distance = min(
                    mj.mj_geomDistance(model, data, sphere, g, 0.2, None) for g in palm
                )
                if distance < 1e-7 or x < -0.015:
                    break
                x -= distance
            else:
                raise RuntimeError(f"Probe did not converge at {y}, {z}")
            hits.append(1000 * x if distance < 1e-7 else np.nan)
    return np.array(hits)


def check():
    for stem in ("left_hand", "right_hand", "both_hands"):
        hands = 2 if stem == "both_hands" else 1
        pair = [
            mj.MjModel.from_xml_path(str(SCENES / f"{stem}_{mode}.xml"))
            for mode in ("scene", "manipulation")
        ]
        for model, count in zip(pair, (1, 4)):
            assert model.njnt == 22 * hands
            assert (
                sum("palm/collision" in model.geom(i).name for i in range(model.ngeom))
                == count * hands
            )
            data = mj.MjData(model)
            mj.mj_forward(model, data)
            assert data.ncon == 0, (stem, data.ncon)
            mj.mj_step(model, data, 500)
            assert np.isfinite(data.qpos).all() and not any(
                w.number for w in data.warning
            )
        for field in (
            "body_mass",
            "body_inertia",
            "jnt_axis",
            "jnt_pos",
            "jnt_range",
            "cam_pos",
            "cam_quat",
            "cam_fovy",
            "skin_vert",
        ):
            np.testing.assert_array_equal(
                getattr(pair[0], field), getattr(pair[1], field)
            )
    delta = probe(SCENES / "right_hand_scene.xml") - probe(
        SCENES / "right_hand_manipulation.xml"
    )
    assert np.isfinite(delta).sum() >= 220 and np.nanmedian(delta) > 0.3
    print(
        f"MuJoCo {mj.__version__}, {np.isfinite(delta).sum()} shared hits, "
        f"median additional travel {np.nanmedian(delta):.2f} mm, "
        f"90th percentile {np.nanpercentile(delta, 90):.2f} mm"
    )


if __name__ == "__main__":
    check()
