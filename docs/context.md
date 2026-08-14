# 上下文管理

## ContextWindow

滑动上下文窗口，按字符粗略估算 token，超出时裁剪。

## ContextCompressor

超出窗口时把中间消息用模型压缩成摘要，保留头部（system）与尾部（最近对话）。
