from omni.isaac.kit import SimulationApp
simulation_app = SimulationApp({"headless": False})

import os
from omni.isaac.core import World
from omni.isaac.core.utils.stage import add_reference_to_stage
from pxr import UsdLux, Sdf

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
scene_path = os.path.join(PROJECT_ROOT, "scenes", "scene.usd")

world = World()

add_reference_to_stage(scene_path, "/World")

# ⭐ 添加光源
stage = world.stage
dome_light = UsdLux.DomeLight.Define(stage, Sdf.Path("/World/DomeLight"))
dome_light.CreateIntensityAttr(2000)

world.reset()

while simulation_app.is_running():
    world.step(render=True)

simulation_app.close()