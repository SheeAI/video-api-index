# Video API Index

[Live calculator](https://huggingface.co/spaces/sgcy2026/video-api-index) · [CSV dataset](https://huggingface.co/datasets/sgcy2026/video-api-prices)

Compare published MiniMax H3 rates for text-only 768p video. Select 5, 10 or 15 seconds and up to 10,000 clips. No login, tracking or generation requests.

Maintained by [vgenv](https://vgenv.com/en/minimax-h3-api), one of the providers in this small sample. Output quality, audio conditions and model revisions may differ. Rates exclude add-ons, discounts and rounding. Sources are linked per row. The MIT license covers the code.

Build with Python 3.11+ using `python3 build.py`, then open `dist/index.html`. Run `python3 -m unittest` to check exports. To suggest an update, include a dated source URL, model tier, billing unit and any special conditions. Please do not post private quotes or account data.

## 中文说明

执行 python3 build.py 后直接打开 dist/index.html，或将 dist/ 用作静态站和 Hugging Face Static Space 根目录。无需 API Key。Dataset 单独使用 prices.csv 和 dataset.md（导出时改名为 README.md）。不要把仓库其他内容部署到公开站点。

添加新一期时复制一份完整 data/YYYY-MM-DD.json 并逐条复查公开来源、分辨率、音频与参考素材费用。每行表示美元每输出秒的百万分之一单位。范围固定为 H3、768p、16:9、纯文本、未用订阅折扣；不等同于同质量、同版本或相同实际扣款。当前仅有一期。保留历史，不覆盖旧文件；更正错误请提供证据。检查 python3 -m unittest 及不同视口的计算和下载。对外发布前确认引用许可。
