# ai_director.py
# Minimal CLI app for story-to-scene generation

import argparse
from modules.story_planner import plan_story
from modules.script_writer import write_script
from modules.visual_generator import generate_scene

def main():
    parser = argparse.ArgumentParser(description="AI Companion Director CLI")
    parser.add_argument('--prompt', type=str, required=True, help="Story prompt")
    args = parser.parse_args()

    print("🎬 AI Companion Director")
    print(f"📜 Prompt: {args.prompt}")
    
    print("\n[1] Planning Story...")
    story_plan = plan_story(args.prompt)
    print(story_plan)

    print("\n[2] Writing Script...")
    script = write_script(story_plan)
    print(script)

    print("\n[3] Generating Scene...")
    scene_path = generate_scene(script)
    print(f"🖼️ Scene saved to: {scene_path}")

if __name__ == "__main__":
    main()
