from typing import Tuple
import numpy as np


class RandomAgent:
    def __init__(self, observation_shape: Tuple[int, ...], num_actions: int):
        super().__init__()
        self.num_actions = num_actions

    def get_action(self, *args, **kwargs):
        
        return np.random.randint(0, self.num_actions)
    
    def update(self, *args, **kwargs):
        # Update is a no-op for the random agent
        return {}
    
if __name__ == "__main__":
    # Example usage
    agent = RandomAgent(observation_shape=(4,), num_actions=2)
    action = agent.get_action()
    print(f"Random action taken: {action}")