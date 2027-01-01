# <p align="center"> Retrieve Kit for Python <img src="https://gitee.com/AngryMouse7891/retrieve-kit-python/badge/star.svg?theme=dark" alt="star" /> <img src="https://gitee.com/AngryMouse7891/retrieve-kit-python/badge/fork.svg?theme=dark" alt="star" /> <img src="https://img.shields.io/github/stars/AngryMouse7891/retrieve-kit-python" alt="GitHub Stars" /> <img src="https://img.shields.io/github/forks/AngryMouse7891/retrieve-kit-python" alt="GitHub Forks" /> </p>

## 简介

这是一个下载文件带进度条的Python库，使用[`requests`](https://pypi.org/project/requests/)进行下载，[`tqdm`](https://pypi.org/project/tqdm/)库作为进度条。]

## 安装

通过`pip`包管理器安装：

```bash
pip install retrieve-kit-python
poetry install retrieve-kit-python #或者使用Poetry
uv pip install retrieve-kit-python #或者使用uv
```

你也可以下载轮子并安装：

```bash
pip install ./v-x.x.x-py3-none-any.whl
```

或者克隆Git仓库并构建轮子：

```bash
git clone https://github.com/AngryMouse7891/retrieve-kit-python.git
cd retrieve-kit-python
uv build
```

## 使用方法

下载一个文件：

```python
from retrieve_kit_python import download_file

download_file("https://ghproxy.io/github.com/MRTangwin8/TheGodBBSLauncher/releases/download/v0.4.3/GodBBSLauncher_0.4.3_x64-setup.exe","inst.exe")
```

## 使用的依赖

| 包名                                          | 最新版本                                       | 描述                        |
| ------------------------------------------- | ------------------------------------------ | ------------------------- |
| [`requests`](https://pypi.org/project/requests)   | ![latest](https://img.shields.io/pypi/v/requests)   | HTTP客户端                   |
| [`tqdm`](https://pypi.org/project/tqdm) | ![latest](https://img.shields.io/pypi/v/tqdm) | 进度条库 |

## 开源许可

使用[MIT许可证](https://choosealicense.com/zh/licenses/mit/)。
