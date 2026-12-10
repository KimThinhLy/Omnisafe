
import omnisafe

# 1. Select the environment
env_id = "SafetyCarGoal1-v0"

# 2. Configure the training
custom_cfgs = {
    "seed": 0,
    "train_cfgs": {
        
        "total_steps": 1_000_000,
        
    },

    "algo_cfgs": {
        "steps_per_epoch": 10_000,
    },

    "logger_cfgs": {
        "use_wandb": False,
        "use_tensorboard": False,
    },
}

# 3. Create the PPO agent
agent = omnisafe.Agent(
    "PPO",
    env_id,
    custom_cfgs=custom_cfgs,
)

# 4. Start training
agent.learn()

print("Training completed!")
