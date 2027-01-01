import requests
from tqdm import tqdm

def download_file(url: str, save_path: str):
    """
    带进度条下载文件函数
    Args:
        url(str): 文件下载url
        save_path(str): 保存路径
    Returns:
        无返回值
    """
    # stream=True：不一次性把整个文件读进内存
    with requests.get(url, stream=True, timeout=30) as response:
        response.raise_for_status()

        total_size = int(response.headers.get("Content-Length", 0))
        block_size = 1024 * 1024  # 每次读取 1 MB

        with open(save_path, "wb") as f, tqdm(
            total=total_size,
            unit="B",
            unit_scale=True,
            unit_divisor=1024,
        ) as pbar:
            for chunk in response.iter_content(chunk_size=block_size):
                if chunk:
                    f.write(chunk)
                    pbar.update(len(chunk))

if __name__ == "__main__":
    download_file(
        "https://ghproxy.io/github.com/MRTangwin8/TheGodBBSLauncher/releases/download/v0.4.3/GodBBSLauncher_0.4.3_x64-setup.exe",
        "./GodBBSLauncher_0.4.3_x64-setup.exe",
    )
