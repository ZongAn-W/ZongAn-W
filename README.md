<img src="./assets/banner.jpg" width="100%" alt="Haotian Wang — Spatiotemporal neural networks" />

<p align="center"><strong>English</strong> · <a href="https://github.com/ZongAn-W/ZongAn-W/blob/main/README.zh-CN.md">简体中文</a></p>

I study how neural networks learn spatial patterns and track how they change over time. I also build tools for comparing models and experimenting with motion in user interfaces.

## Spatiotemporal neural networks

How can a model use both fixed features like terrain and changing conditions like the seasons to forecast several steps ahead?

**[Shared Conditional Gating (SCG)](https://github.com/ZongAn-W/mars-ozone-forecasting)** I use the same gate at three points in SimVP — after spatial encoding, between temporal blocks, and before spatial decoding. The gate uses elevation and solar longitude to account for terrain and season. In my Mars ozone experiment, the model uses 20 time steps of atmospheric data to predict ozone maps for the next 20.

[Prepare the data](https://github.com/ZongAn-W/mars-ozone-forecasting#data) · [Train and evaluate](https://github.com/ZongAn-W/mars-ozone-forecasting#run)

**[AstraAtmos](https://github.com/ZongAn-W/AstraAtmos)** I built this atmospheric forecasting platform with Python and React. You can test your own model against historical data, compare forecasts, or pick a point on a 3D globe to see how local conditions change over time.

[Add a model](https://github.com/ZongAn-W/AstraAtmos/blob/main/docs/uploaded-model-training.md) · [Linux setup (Chinese)](https://github.com/ZongAn-W/AstraAtmos/blob/main/scripts/deploy/README_DEPLOY_CN.md)

## Interaction design

**[FeelCurve](https://feelcurve.com/)** How close should the pointer get before a button starts following it? Adjust the magnetic radius and spring damping, feel the difference, then copy an AI prompt with your exact settings for React, Vue, vanilla JavaScript, or GSAP.

[Try the button](https://feelcurve.com/effects/magnetic-button) · [All effects](https://feelcurve.com/#effects) · [Source](https://github.com/ZongAn-W/FeelCurve)

<details>
<summary><strong>Other projects and earlier research</strong></summary>

- [Yantu](https://github.com/ZongAn-W/Yantu) adjusts your study plan based on the time you actually spend learning each day.
- [DeskTopPet](https://github.com/ZongAn-W/DeskTopPet) is a Windows companion that walks across monitors, chats, and remembers past conversations.
- [AAbird](https://github.com/ZongAn-W/AAbird) maps suitable habitats for resident birds in Shanghai using eBird observations and environmental data.
- [AAOZONE](https://github.com/ZongAn-W/AAOZONE) and [CSG](https://github.com/ZongAn-W/CSG) contain my early experiments with spatiotemporal forecasting and conditional gating.
- [AAWIFI](https://github.com/ZongAn-W/AAWIFI) explores sensing with Wi-Fi channel state information, with a dashboard and embedded deployment code.

</details>

<details>
<summary><strong>GitHub stats and most-used languages</strong></summary>

<img src="./assets/stats.svg" width="100%" alt="Public repositories, stars, followers, and most-used languages, updated daily" />

</details>
