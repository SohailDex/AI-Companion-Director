# modules/visual_generator.py
import os

def generate_scene(script):
    scene_file = "/tmp/scene.txt"
    with open(scene_file, "w") as f:
        f.write("Generated scene based on script:\n" + script)
    return scene_file
