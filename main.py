
import omnisafe

# 1. Select the environment
env_id = "SafetyCarGoal1-v0"

# 2. Configure the training
custom_cfgs = {
    "seed": 3,
    "train_cfgs": {
        
        "total_steps": 500_000,
        #"vector_env_nums": 1,
        #"parallel": 1,
        "torch_threads": 1,
        
    },

    "algo_cfgs": {
        "steps_per_epoch": 5000,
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
