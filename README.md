<img src="./assets/banner.jpg" width="100%" alt="Haotian Wang — Mars forecasting and interaction design" />

I use PyTorch to forecast ozone levels on Mars and build tools to explore the results. For a change of scale, I design micro-interactions you can tune in your browser.

## 火星大气研究

**[火星臭氧预测](https://github.com/ZongAn-W/mars-ozone-forecasting)** 用过去 20 个时间步的大气数据，预测接下来 20 步的全球臭氧分布。模型通过共享条件门控（SCG），在三个阶段引入火星地形和季节信息。

[准备数据](https://github.com/ZongAn-W/mars-ozone-forecasting#data) · [训练与评估](https://github.com/ZongAn-W/mars-ozone-forecasting#run)

**[AstraAtmos](https://github.com/ZongAn-W/AstraAtmos)** 我用 Python 和 React 搭建了行星大气实验平台。在三维火星上选一点，就能看到当地臭氧随季节变化的曲线。也可以训练模型，用历史数据比较预测结果。

[接入自己的模型](https://github.com/ZongAn-W/AstraAtmos/blob/main/docs/uploaded-model-training.md) · [部署指南](https://github.com/ZongAn-W/AstraAtmos/blob/main/scripts/deploy/README_DEPLOY_CN.md)

## 交互设计

**[FeelCurve · 手感](https://feelcurve.com/)** 指针离按钮多近，按钮才开始跟随？拖动滑块调整磁场半径和弹簧阻尼，实时预览动效，再复制带有这些参数的 AI 提示词。支持 React、Vue、原生 JavaScript 和 GSAP。

[试玩磁吸按钮](https://feelcurve.com/effects/magnetic-button) · [浏览全部动效](https://feelcurve.com/#effects) · [查看源码](https://github.com/ZongAn-W/FeelCurve)

<details>
<summary><strong>其他作品与早期研究</strong></summary>

- [Yantu · 不白学](https://github.com/ZongAn-W/Yantu) 根据每天实际投入的时间，调整接下来的学习计划。
- [DeskTopPet](https://github.com/ZongAn-W/DeskTopPet) 一只会在多块屏幕间散步的 Windows 桌面宠物，支持对话和长期记忆。
- [AAbird](https://github.com/ZongAn-W/AAbird) 用 eBird 观测记录和环境数据，预测上海留鸟的适宜栖息地。
- [AAOZONE](https://github.com/ZongAn-W/AAOZONE) 和 [CSG](https://github.com/ZongAn-W/CSG) 火星臭氧预测与条件门控的早期实验。
- [AAWIFI](https://github.com/ZongAn-W/AAWIFI) 用 WiFi 信道状态信息做感知实验，包含仪表盘和嵌入式部署代码。

</details>

<details>
<summary><strong>GitHub 统计与常用语言</strong></summary>

<img src="./assets/stats.svg" width="100%" alt="公开仓库数、收到的星标、关注者和常用编程语言，每日自动更新" />

</details>

<sub>火星影像改编自 <a href="https://images.nasa.gov/details/PIA00407">NASA/JPL/USGS · Viking</a></sub>
