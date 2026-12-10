import os
import re
import omnisafe

LOG_DIR = r"C:\Users\Kim Thinh Ly\Desktop\Uni\Semester_7\RL(Lab)\Omnisafe\runs\PPO-{SafetyCarGoal1-v0}\seed-003-2026-12-09-17-44-11"

# Find all checkpoints and sort them by epoch number
ckpt_dir = os.path.join(LOG_DIR, "torch_save")
models = [f for f in os.listdir(ckpt_dir) if re.fullmatch(r"epoch-\d+\.pt", f)]
models.sort(key=lambda f: int(re.search(r"\d+", f).group()))

for model in models:
    epoch = re.search(r"\d+", model).group()
    out_dir = os.path.join(LOG_DIR, "video_by_epoch", f"epoch-{epoch}")

    evaluator = omnisafe.Evaluator()
    evaluator.load_saved(
        save_dir=LOG_DIR,
        model_name=model,
        render_mode="rgb_array",
        camera_name="track",
        width=512,
        height=512,
    )
    evaluator.render(num_episodes=1, save_replay_path=out_dir)
    print(f"Done: {model} -> {out_dir}")