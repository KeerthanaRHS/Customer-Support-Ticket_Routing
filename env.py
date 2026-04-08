from tasks import TASKS
from grader import grade

class OpenEnv:
    def __init__(self):
        self.index = 0
        self.state = None

    def reset(self):
        self.index = 0
        self.state = {"ticket": TASKS[self.index]["ticket"], "step": 0}
        return self.state

    def step(self, action):
        correct = TASKS[self.index]["label"]
        reward = grade(action["category"], correct)

        done = True
        return {
            "state": self.state,
            "reward": reward,
            "done": done,
            "info": {"correct": correct}
        }

    def state_fn(self):
        return self.state