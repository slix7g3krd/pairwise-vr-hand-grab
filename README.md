# pairwise-vr-hand-grab

## 领域

游戏、图形与多媒体

## 主题

VR 手部抓取与触觉反馈

## 说明

手位时间回溯、抓取速度继承、双手所有权仲裁。

初始状态下 `game/vr_grab.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
