class AgentMemory:
    """
    Stores recruiter conversation state.
    """

    def __init__(self):
        self.state = {}

    def update(self, key, value):
        self.state[key] = value

    def get(self, key):
        return self.state.get(key)

    def get_all(self):
        return self.state

    def clear(self):
        self.state = {}