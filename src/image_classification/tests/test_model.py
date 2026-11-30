
import torch

from image_classification.model import Net


def test_model_output_shape() -> None:
    """モデルが10クラスの出力を返すことを確認する."""
    model = Net()
    images = torch.randn(4, 3, 32, 32)

    outputs = model(images)

    assert outputs.shape == (4, 10)


def test_model_output_is_finite() -> None:
    """モデルの出力にNaNや無限大がないことを確認する."""
    model = Net()
    images = torch.randn(4, 3, 32, 32)

    outputs = model(images)

    assert torch.isfinite(outputs).all()
