import torch
import torch.nn as nn
import torch.nn.functional as F
import random

# ----------------------------
# Quantum-like Microtubule Layer
# ----------------------------

class QuantumMicrotubule(nn.Module):
    def __init__(self, size):
        super().__init__()
        self.size = size

        # latent "quantum state"
        self.state = nn.Parameter(torch.randn(size))

    def collapse(self):
        """
        Simulate Orch-OR collapse:
        stochastic but biased by amplitude
        """
        probs = torch.softmax(self.state, dim=0)
        idx = torch.multinomial(probs, 1).item()

        collapsed = torch.zeros_like(self.state)
        collapsed[idx] = 1.0

        # update state (like decoherence + reset)
        self.state.data = 0.9 * self.state.data + 0.1 * collapsed

        return collapsed


# ----------------------------
# Neural Orchestration Network
# ----------------------------

class Cortex(nn.Module):
    def __init__(self, size):
        super().__init__()
        self.fc1 = nn.Linear(size, size)
        self.fc2 = nn.Linear(size, size)

    def forward(self, x):
        x = torch.tanh(self.fc1(x))
        x = torch.tanh(self.fc2(x))
        return x


# ----------------------------
# Self Model (DMN-like)
# ----------------------------

class SelfModel(nn.Module):
    def __init__(self, size):
        super().__init__()
        self.recurrent = nn.Linear(size, size)

    def forward(self, x):
        return torch.tanh(self.recurrent(x))


# ----------------------------
# Full Free Will System
# ----------------------------

class FreeWillAgent(nn.Module):
    def __init__(self, size=64):
        super().__init__()

        self.cortex = Cortex(size)
        self.quantum = QuantumMicrotubule(size)
        self.self_model = SelfModel(size)

        self.decision_layer = nn.Linear(size, 4)  # 4 actions

    def forward(self, state):
        # Classical processing
        cortex_out = self.cortex(state)

        # Quantum collapse event
        quantum_event = self.quantum.collapse()

        # Combine (Orchestration)
        combined = cortex_out + quantum_event

        # Self-referential loop
        self_state = self.self_model(combined)

        # Decision (free will output)
        logits = self.decision_layer(self_state)
        action = torch.argmax(logits).item()

        return action, self_state


# ----------------------------
# Simulation
# ----------------------------

def run_simulation(steps=50):
    agent = FreeWillAgent()
    state = torch.randn(64)

    for step in range(steps):
        action, state = agent(state)
        print(f"Step {step}: Action = {action}")


if __name__ == "__main__":
    run_simulation(100)
