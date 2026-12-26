<p align="center">
<a href="https://wanchenrui.github.io/lab/mppt/">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/chenrui-mobile.svg">
    <img width="100%" src="./assets/chenrui.svg" alt="Chenrui · 功率软件工程师。点击打开光伏局部遮挡下的双峰 MPPT 仿真实验。">
  </picture>
</a>
</p>

<p align="center">
  <a href="https://wanchenrui.github.io/">CHENRUI / LAB</a> ·
  <a href="https://github.com/Wanchenrui?tab=repositories&amp;type=source">项目</a> ·
  <a href="https://github.com/Wanchenrui/Wanchenrui/blob/main/README.en.md">English</a>
</p>

我在摩瓦新能源科技有限公司担任功率软件工程师，负责<strong>光伏微型逆变器</strong>和<strong>直流耦合储能系统</strong>的控制软件开发。

### 为什么会差 56.40 W？

封面展示了[光伏 MPPT 仿真](https://wanchenrui.github.io/lab/mppt/)中的双峰曲线。两块组件串联，其中一块受遮挡。扰动观察法每走一步就比较功率，功率下降便反向，因此可能跨不过两峰之间的低谷。

步长同为 1 V，从 **60 V** 出发，算法在 69 V 附近往返，最高读到 **174.00 W**。只把起点改成 **16 V**，就能找到 32 V 处的 **230.40 W**。[Python 复算 ↗](./examples/mppt.py)

### 工程项目

- **[PowerScope](https://github.com/Wanchenrui/PowerScope)**　从 [ELF / DWARF](https://github.com/Wanchenrui/PowerScope/blob/main/power_scope/debug/elf_parser.py) 解析变量，用 [MCU 调试桩](https://github.com/Wanchenrui/PowerScope/blob/main/mcu_debug_stub/debug_monitor.c) 采样，在桌面端回放波形、测量时间差。
- **[LDAS](https://github.com/Wanchenrui/LDAS-Final-Version)**　用 [强跟踪无迹卡尔曼滤波器](https://github.com/Wanchenrui/LDAS-Final-Version/blob/main/src/filters/stukf.py) 估计负载变化，研究逆变器的功率调节与防逆流控制。
- **[LoomGit](https://github.com/Wanchenrui/loomgit)**　在 Git 工作台中用 [Rust 插件](https://github.com/Wanchenrui/loomgit/tree/main/packages/plugin-embedded-diff) 对比 STM32、Keil 等嵌入式工程的配置变更。

### 交互实验

<p align="center">
  <a href="https://wanchenrui.github.io/lab/"><img width="49%" src="./assets/ac-power.svg" alt="单相功率实验。调节电流相位，观察瞬时功率和功率三角形。"></a> <a href="https://wanchenrui.github.io/lab/pll/"><img width="49%" src="./assets/pll.svg" alt="SRF-PLL 锁相实验。切换频率阶跃、相位跳变和五次谐波，比较频率响应。"></a>
</p>

[单相功率](https://wanchenrui.github.io/lab/) · 电流滞后 60° 时，瞬时功率在哪些时段为负？<br>[SRF-PLL 锁相](https://wanchenrui.github.io/lab/pll/) · 电网频率从 50 Hz 跳到 52 Hz，环路自然频率如何影响跟踪速度？

---

毕业于合肥工业大学智能电网信息工程专业。在校期间参与配电网事件驱动电压调控和基于深度强化学习的新能源配电网实时控制研究。获全国大学生电子设计竞赛省级奖及多项数学建模竞赛奖。
