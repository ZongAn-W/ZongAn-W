<img src="./assets/banner.jpg" width="100%" alt="Haotian Wang — Spatiotemporal neural networks" />

I study how neural networks learn spatial patterns and how those patterns evolve over time. I also build tools for comparing models and designing interactions.

## 时空神经网络研究

我关注多步预测中的一个问题：地形这样固定的空间信息，和季节这样随时间变化的条件，怎样共同影响模型对未来的判断？

**[共享条件门控（SCG）](https://github.com/ZongAn-W/mars-ozone-forecasting)** 我在 SimVP 的空间编码后、时序模块之间和空间解码前复用同一组门控参数，用地形和太阳黄经提供条件信息。在火星臭氧实验中，模型根据过去 20 步的大气数据预测未来 20 步的臭氧分布。

[准备数据](https://github.com/ZongAn-W/mars-ozone-forecasting#data) · [训练与评估](https://github.com/ZongAn-W/mars-ozone-forecasting#run)

**[AstraAtmos](https://github.com/ZongAn-W/AstraAtmos)** 我用 Python 和 React 搭建了一个大气预测实验平台。可以接入自己的模型，用历史数据对比预测结果，也可以在三维地图上选一个位置，查看当地大气变量随时间变化的曲线。

[接入自己的模型](https://github.com/ZongAn-W/AstraAtmos/blob/main/docs/uploaded-model-training.md) · [部署指南](https://github.com/ZongAn-W/AstraAtmos/blob/main/scripts/deploy/README_DEPLOY_CN.md)

## 交互设计

**[FeelCurve · 手感](https://feelcurve.com/)** 指针离按钮多近，按钮才开始跟随？拖动滑块调整磁场半径和弹簧阻尼，实时预览动效，再复制带有这些参数的 AI 提示词。支持 React、Vue、原生 JavaScript 和 GSAP。

[试玩磁吸按钮](https://feelcurve.com/effects/magnetic-button) · [浏览全部动效](https://feelcurve.com/#effects) · [查看源码](https://github.com/ZongAn-W/FeelCurve)

<details>
<summary><strong>其他作品与早期研究</strong></summary>

- [Yantu · 不白学](https://github.com/ZongAn-W/Yantu) 根据每天实际投入的时间，调整接下来的学习计划。
- [DeskTopPet](https://github.com/ZongAn-W/DeskTopPet) 一只会在多块屏幕间散步的 Windows 桌面宠物，支持对话和长期记忆。
- [AAbird](https://github.com/ZongAn-W/AAbird) 用 eBird 观测记录和环境数据，预测上海留鸟的适宜栖息地。
- [AAOZONE](https://github.com/ZongAn-W/AAOZONE) 和 [CSG](https://github.com/ZongAn-W/CSG) 时空预测与条件门控的早期实验。
- [AAWIFI](https://github.com/ZongAn-W/AAWIFI) 用 WiFi 信道状态信息做感知实验，包含仪表盘和嵌入式部署代码。

</details>

<details>
<summary><strong>GitHub 统计与常用语言</strong></summary>

<img src="./assets/stats.svg" width="100%" alt="公开仓库数、收到的星标、关注者和常用编程语言，每日自动更新" />

</details>
