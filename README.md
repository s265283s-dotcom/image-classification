# CIFAR-10 Image Classification

## 概要
PyTorch公式チュートリアルで公開されているCIFAR-10画像分類用CNNモデルをもとに、コードの可読性と保守性を向上させるための改善を行った。

## 参考にしたプログラム
[PyTorch - Training a Classifier](https://docs.pytorch.org/tutorials/beginner/blitz/cifar10_tutorial.html)

## 改善内容
- 関数の引数と戻り値に型ヒントを追加
- クラスおよび関数にDocstringを追加
- pytestによる自動テストを追加

## テスト内容
以下の2項目について動作確認を行った。

1. 入力画像4枚に対して、10クラス分の出力が得られること
2. モデルの出力にNaNやinfなどの異常な数値が含まれないこと

実行結果：2 passed

## 使用技術
- Python 3.12
- PyTorch
- uv
- pytest

## 実行方法
```bash
uv sync
uv run pytest -v
```