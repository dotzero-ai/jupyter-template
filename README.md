# jupyter-template

快速訓練並產出 ONNX 模型的 Jupyter 範本。

| 檔案 | 用途 |
|---|---|
| `YOLO 訓練.ipynb` | 用 Ultralytics YOLO 訓練資料集，或把既有的 YOLO 權重（`best.pt`）轉成 ONNX |

## 授權

AGPL-3.0，因為範本使用 Ultralytics（AGPL-3.0）。

## 需求

Jupyter，Python 3.10 以上，已裝 PyTorch、OpenCV、`onnx`、PyYAML。Ultralytics 由範本自己安裝。

## 資料夾

範本在有 `datasets/` 和 `exports/` 的那一層讀寫，`.ipynb` 放在那一層或它的子資料夾都可以。

```
datasets/<名稱>/yolo/data.yaml    YOLO 格式資料集（train 與 val）
datasets/<名稱>/weights/best.pt   要轉檔的既有權重（選填）
datasets/<名稱>/job.json          預設值 model_name、img_size（選填）
exports/<NAME>.onnx               輸出的模型
exports/<NAME>.json               類別順序與前處理設定
```

## 使用方式

1. 把資料集放進 `datasets/<名稱>/`。
2. 在第一格填參數，不填就用預設。
3. 執行全部儲存格（Run → Run All Cells）。有 GPU 就用 GPU，沒有就用 CPU。
4. 最後一格顯示訓練曲線、混淆矩陣、PR 與 F1 曲線和驗證圖；F1 曲線圖例的「all classes … at 0.41」就是建議的信心門檻。

| 參數 | 預設 | 說明 |
|---|---|---|
| `DATASET` | 空白 | 資料集資料夾；空白用 `datasets/` 下最新的一個 |
| `NAME` | `yolo` | 輸出檔名 |
| `MODE` | `auto` | `auto`：有 `weights/best.pt` 就轉檔，否則訓練；`convert` 只轉檔；`train` 重新訓練（有既有權重就接著訓練） |
| `WEIGHTS` | 空白 | 空白：`weights/best.pt`，沒有就用 `job.json` 的 `model_name`，再沒有用 `yolo11n.pt` |
| `EPOCHS` | 50 | 訓練輪數 |
| `IMGSZ` | 0 | 0：`job.json` 的 `img_size`，沒有就 640 |
| `BATCH` | 0 | 0：有 GPU 用 16，否則 4 |

## 離線

- 把 wheel 檔放進 `wheels/`，範本會用 `--no-index --find-links wheels` 安裝 Ultralytics 與相依套件。
- 版本固定的完整 wheel 清單（x86_64、Python 3.11；ARM 主機把 `manylinux2014_x86_64` 換成 `manylinux2014_aarch64`）：
  `pip download --no-deps -d wheels --only-binary=:all: --platform manylinux2014_x86_64 --python-version 3.11 ultralytics==8.4.222 polars==2.2.0 polars-runtime-32==2.2.0 nvidia-ml-py==13.615.71 ultralytics-thop==2.2.5 ultralytics-platform==0.1.122`
- 範本預設關閉 Ultralytics 的更新檢查與網路探測；字型（`Arial.ttf`）仍會在訓練時下載，無法關閉，離線時請先放進 Ultralytics 設定資料夾。
- 預訓練權重（例如 `yolo11n.pt`）放在範本讀寫的那一層，或在 `WEIGHTS` 填路徑。

## 檢查

`python3 check.py` 檢查每個 `.ipynb`：格式、`parameters` 儲存格、沒有輸出、授權檔頭。
