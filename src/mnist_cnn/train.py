from __future__ import annotations

import torch
from torch import nn

from src.mnist_cnn.dataset import create_dataloader
from src.mnist_cnn.model import build_model


def main() -> None:
    torch.manual_seed(42)
    train_loader, _, _ = create_dataloader(
        batch_size=64,
        seed=42,
    )

    model = build_model("mlp")
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
    loss_function = nn.CrossEntropyLoss()

    images, labels = next(iter(train_loader))
    predictions = model(images)
    loss = loss_function(predictions, labels)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    print("图片形状 =", images.shape)
    print("标签形状 =", labels.shape)
    print("预测形状 =", predictions.shape)
    with torch.no_grad():
        updated_loss = loss_function(model(images), labels)

    print("更新前损失 =", loss.item())
    print("更新后损失 =", updated_loss.item())


if __name__ == "__main__":
    main()