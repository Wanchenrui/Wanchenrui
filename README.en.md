<p align="center">
<a href="https://wanchenrui.github.io/lab/mppt/">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/chenrui-mobile.svg">
    <img width="100%" src="./assets/chenrui.svg" alt="Chenrui · Power Software Engineer. Open the simulation of a partially shaded PV string with two power peaks.">
  </picture>
</a>
</p>

<p align="center">
  <a href="https://wanchenrui.github.io/">CHENRUI / LAB</a> ·
  <a href="https://github.com/Wanchenrui?tab=repositories&amp;type=source">Projects</a> ·
  <a href="https://github.com/Wanchenrui">简体中文</a>
</p>

I develop control firmware for **PV microinverters** and **DC-coupled battery storage systems** at 摩瓦新能源科技有限公司.

### How can the starting voltage make a 56.40 W difference?

In the [PV simulation](https://wanchenrui.github.io/lab/mppt/), shading one of two series-connected modules creates two peaks. A perturb-and-observe tracker reverses direction when power drops, so it can get stuck on the lower peak.

Keep the step at 1 V. From **60 V**, the tracker oscillates around 69 V and reaches **174.00 W**. From **16 V**, it finds **230.40 W** at 32 V. [Reproduce in Python ↗](./examples/mppt.py)

### Engineering projects

- **[PowerScope](https://github.com/Wanchenrui/PowerScope)** reads [ELF and DWARF symbols](https://github.com/Wanchenrui/PowerScope/blob/main/power_scope/debug/elf_parser.py), samples variables through an [MCU debug stub](https://github.com/Wanchenrui/PowerScope/blob/main/mcu_debug_stub/debug_monitor.c) and replays waveforms for timing measurements.
- **[LDAS](https://github.com/Wanchenrui/LDAS-Final-Version)** uses a [strong tracking unscented Kalman filter](https://github.com/Wanchenrui/LDAS-Final-Version/blob/main/src/filters/stukf.py) to estimate changing loads and study inverter output control to limit grid export.
- **[LoomGit](https://github.com/Wanchenrui/loomgit)** is a Git workbench with an [embedded project diff plugin](https://github.com/Wanchenrui/loomgit/tree/main/packages/plugin-embedded-diff) that highlights configuration changes in STM32 and Keil projects.

### Interactive experiments

<p align="center">
  <a href="https://wanchenrui.github.io/lab/"><img width="49%" src="./assets/ac-power.svg" alt="Single-phase AC power. Vary the phase shift to see how instantaneous, active and reactive power change."></a> <a href="https://wanchenrui.github.io/lab/pll/"><img width="49%" src="./assets/pll.svg" alt="SRF-PLL. Compare responses to frequency steps, phase jumps and fifth harmonics."></a>
</p>

[AC power](https://wanchenrui.github.io/lab/) · When does instantaneous power go negative if current lags voltage by 60°?<br>[SRF-PLL](https://wanchenrui.github.io/lab/pll/) · How does the loop’s natural frequency affect tracking when the grid steps from 50 Hz to 52 Hz?

---

I studied Smart Grid Information Engineering at Hefei University of Technology. I worked on event-triggered voltage regulation and deep reinforcement learning for distribution grid control. I received a provincial prize in the National Undergraduate Electronics Design Contest and several mathematical modeling awards.
