# 🎬 AI Companion Director (CLI Edition)

This is a minimal command-line prototype for the AI Companion Director project.

## 🌟 Features
- Multi-agent simulation: Story Planner → Script Writer → Visual Generator
- End-to-end pipeline using a single prompt
- CLI interface to test the concept

## 🚀 How to Run

```bash
python ai_director.py --prompt "A teen finds a portal to a cyberpunk future"
```

## 🧠 Modules
- `story_planner.py`: Plans the story structure
- `script_writer.py`: Writes scenes from plan
- `visual_generator.py`: Generates placeholder scene output

## 🛠️ Future Work
- Integrate real LLM APIs (OpenAI, Claude)
- Add image generation (DALL·E, Stability)
- Extend to audio/music with Bark or TTS
