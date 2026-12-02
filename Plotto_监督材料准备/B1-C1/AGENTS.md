# DeepSeek 故事生成

- 用 `DeepSeek_单篇试跑/generate_outline.py` 生成大纲，用 `DeepSeek_单篇试跑/generate_story.py` 生成和导出正文。
- 已有模型段落 JSON 时，将它保存为 `R<编号>_正文_模型原始.json`，通过 `generate_story.py --model-output` 配合对应大纲导出正式正文。
- 交付正式正文 JSON 前，检查 `masterplot.B.stages` 的 P 序列与输入情节链逐项一致。正式 `R<编号>_正文.json` 由正文脚本的统一导出入口生成。
