from __future__ import annotations

import torch
from torch import nn


class MLP(nn.Module):

    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Flatten(),
            nn.Linear(28 * 28, 256),
            nn.ReLU(),
            nn.Dropout(p=0.2),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Linear(128, 10),
        )

    def forward(self, images: torch.Tensor) -> torch.Tensor:
        return self.network(images)


def build_model(name: str = "mlp") -> nn.Module:
    if name == "mlp":
        return MLP()

    raise ValueError("only 'mlp' is supported")