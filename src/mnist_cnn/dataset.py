from __future__ import annotations

from pathlib import Path
from typing import Optional, Tuple

import torch
from torch.utils.data import DataLoader, random_split
from torchvision import datasets, transforms

MNIST_MEAN = 0.1307
MNIST_STD = 0.3081

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_DIR = REPO_ROOT / "data"

_EXPECTED_FILES = (
    "train-images-idx3-ubyte",
    "train-labels-idx1-ubyte",
    "t10k-images-idx3-ubyte",
    "t10k-labels-idx1-ubyte",
)


def _check_mnist_files(root: Path, download: bool) -> None:
    if download:
        return
    raw = root / "MNIST" / "raw"
    missing = [name for name in _EXPECTED_FILES if not (raw / name).is_file()]
    if missing:
        raise FileNotFoundError(
            "MNIST 数据不完整，缺少: " + ", ".join(missing)
            + "；请把 4 个 .gz 及解压文件放到 " + str(raw)
            + "，或显式传 download=True 首次下载"
        )


def create_dataloader(
        data_dir: Optional[Path] = None,
        batch_size: int = 64,
        validation_size: int = 5000,
        seed: int = 42,
        download: bool = False,
) -> Tuple[DataLoader, DataLoader, DataLoader]:
    """创建训练、验证和测试数据加载器。"""
    if data_dir is None:
        data_dir = DEFAULT_DATA_DIR
    root = Path(data_dir)
    _check_mnist_files(root, download)

    transform = transforms.Compose(
        [
            transforms.ToTensor(),
            transforms.Normalize((MNIST_MEAN, ), (MNIST_STD,)),
         ]
    )

    train_dataset = datasets.MNIST(
        root=root,
        train=True,
        download=download,
        transform=transform,
    )

    test_dataset = datasets.MNIST(
        root=root,
        train=False,
        download=download,
        transform=transform,
    )

    train_size = len(train_dataset) - validation_size
    generator = torch.Generator().manual_seed(seed)

    train_subset, validation_subset = random_split(
        train_dataset,
        [train_size, validation_size],
        generator=generator,
    )

    train_loader = DataLoader(
        dataset=train_subset,
        batch_size=batch_size,
        shuffle=True,
        num_workers=0,
        pin_memory=False,
    )

    validation_loader = DataLoader(
        validation_subset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=0,
        pin_memory=False,
    )

    test_loader = DataLoader(
        test_dataset,
        batch_size=batch_size,
        shuffle=False,
        num_workers=0,
        pin_memory=False,
    )

    return train_loader, validation_loader, test_loader