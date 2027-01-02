# 具身评测排行榜

[切换指标与搜索方法](https://gyongz.github.io/awesome-embodied-research/?tab=boards) · [数据集与评测基准](RESOURCES.md)

本站按各分榜首列指标降序排列，同分并列。任务、训练方式和硬件不同的结果不能直接横比。自报指提交方提供的结果，特殊评测条件可在网页查看。

## RoboTwin 2.0 · 联合训练

50 项双臂任务，每项在标准和随机化环境各测 100 次。均值取两组成功率的算术平均。一个策略覆盖全部任务。

[官方来源](<https://robotwin-platform.github.io/leaderboard.html>) · 来源更新 2026-12-02 · 最近采集成功 2027-01-02

| 排名 | 方法 | 提交方 | 条件 | 平均成功率 % | 标准环境 % | 随机环境 % |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [Noe-0-Preview](<https://github.com/XPolicyLab/XPolicyLab/pull/271>) | Noematrix | 无深度 · 自报 | 90.87 | 94.30 | 87.44 |
| 2 | [HumanWAM-Goal](<https://github.com/XPolicyLab/XPolicyLab/pull/232>) | Open-HumanWAM Team (DAGroup, PKU) | 无深度 · 自报 | 89.58 | 92.66 | 86.50 |
| 3 | CloudRobo-WM | CloudRobo Team | 无深度 | 88.98 | 95.28 | 82.68 |
| 4 | Motubrain 2.0 | Motubrain | 使用深度 | 87.29 | 91.42 | 83.16 |
| 5 | Awomo-0.6 | Awomo | 无深度 | 86.47 | 88.16 | 84.78 |
| 6 | GO-3 Nano Preview | AGIBOT | 无深度 | 85.01 | 88.54 | 81.48 |
| 7 | PrismWAM\* | THU &amp; NVIDIA | 使用深度 | 83.67 | 91.84 | 75.50 |
| 8 | PICA-WAM | Yude Zou | 无深度 | 82.69 | 90.68 | 74.70 |
| 9 | CloudRobo-WM-Preview | CloudRobo Team | 无深度 | 81.95 | 88.90 | 75.00 |
| 10 | MWA-Phoenix | Anyverse &amp; OpenPhoenix | 无深度 | 79.48 | 86.54 | 72.42 |
| 11 | SLA | HKUST(GZ) &amp; OLA | 无深度 | 79.15 | 85.96 | 72.34 |
| 12 | PatchWAM | PatchWAM Team | 无深度 | 79.14 | 91.56 | 66.72 |
| 13 | ME-Dex-1.0 | Li Auto Inc. | 无深度 | 78.85 | 89.58 | 68.12 |
| 14 | EWAM | EWAM Team | 无深度 | 77.12 | 82.16 | 72.08 |
| 15 | ViGAR | PKU DAGroup &amp; AGIBOT | 无深度 | 74.51 | 82.00 | 67.02 |
| 16 | UniWAM | OLA-HKUSTGZ | 无深度 | 71.34 | 75.12 | 67.56 |
| 17 | PrismWAM | THU &amp; NVIDIA | 使用深度 | 70.57 | 87.98 | 53.16 |
| 18 | GigaBrain-0.7 | GigaAI | 无深度 | 67.36 | 66.80 | 67.92 |
| 19 | WorldLA | ISCAS | 无深度 | 64.46 | 82.18 | 46.74 |
| 20 | WorldScape Policy 2.0 | ManiFold AI | 无深度 | 61.71 | 84.92 | 38.50 |
| 21 | 4D-WAM | OpenHelix Robotics | 无深度 | 61.65 | 81.50 | 41.80 |
| 22 | π0.5 | RoboTwin Team | 无深度 | 58.33 | 70.66 | 46.00 |
| 23 | OLA-Geo | OLA-HKUSTGZ | 无深度 | 58.30 | 82.96 | 33.64 |
| 24 | Spatial Forcing | RoboTwin Team | 无深度 | 51.96 | 77.18 | 26.74 |
| 25 | X-WAM | RoboTwin Team | 无深度 | 47.91 | 69.98 | 25.84 |
| 26 | X-VLA | RoboTwin Team | 无深度 | 44.46 | 67.96 | 20.95 |
| 27 | Abot-M0 | RoboTwin Team | 无深度 | 43.88 | 57.40 | 30.36 |
| 28 | EventVLA | RoboTwin Team | 无深度 | 40.66 | 65.58 | 15.74 |
| 29 | Xiaomi Robotics-0 | RoboTwin Team | 无深度 | 40.54 | 62.86 | 18.22 |
| 30 | FastWAM | RoboTwin Team | 无深度 | 39.84 | 77.76 | 1.92 |
| 31 | GalaxeaVLA | RoboTwin Team | 无深度 | 37.72 | 62.72 | 12.72 |
| 32 | Discrete Forcing | OpenHelix Team | 无深度 | 35.26 | 59.32 | 11.20 |
| 33 | AHA-WAM | RoboTwin Team | 无深度 | 33.76 | 64.32 | 3.20 |
| 34 | starVLA | RoboTwin Team | 无深度 | 24.84 | 46.52 | 3.16 |

## RoboTwin 2.0 · 单任务微调

50 项双臂任务，每项在标准和随机化环境各测 100 次。均值取两组成功率的算术平均。每个任务单独微调。

[官方来源](<https://robotwin-platform.github.io/leaderboard.html>) · 来源更新 2026-12-02 · 最近采集成功 2027-01-02

| 排名 | 方法 | 提交方 | 条件 | 平均成功率 % | 标准环境 % | 随机环境 % |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | π0 | RoboTwin Team | 无深度 | 31.38 | 46.42 | 16.34 |
| 2 | DP3 | RoboTwin Team | 使用深度 | 30.10 | 55.24 | 4.96 |
| 3 | RDT | RoboTwin Team | 无深度 | 24.11 | 34.50 | 13.72 |
| 4 | ACT | RoboTwin Team | 无深度 | 15.74 | 29.74 | 1.74 |
| 5 | DP | RoboTwin Team | 无深度 | 14.34 | 28.04 | 0.64 |

## RoboCasa365 · 多任务

多任务学习榜共 50 项任务。综合分沿用官方 Overall，分项为原子任务、已见组合和未见组合的成功率。

[官方来源](<https://robocasa.ai/leaderboard.html>) · 来源更新 2026-12-17 · 最近采集成功 2026-12-23 · **沿用上次结果**

| 排名 | 方法 | 提交方 | 条件 | 综合分 | 原子任务 % | 已见组合 % | 未见组合 % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [HexaShell](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/HexaShell-1.5_2026_10_31.md>) | HexaFuture | Agent | 77.10 | 84.40 | 70.00 | 76.10 |
| 2 | [Cog-WM LHMM](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/Cog-WM-LHMM_2026_11_04.md>) | Cog-WM Team | Agent + WAM | 65.20 | 87.30 | 65.40 | 40.00 |
| 3 | [Motubrain 2.0](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/motubrain2_2026_11_10.md>) | Motubrain team | WAM | 62.10 | 83.50 | 64.80 | 35.20 |
| 4 | [Axiom-0](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/Axiom-0_2026_10_01.md>) | 4Axiom Robotics | VLA | 61.60 | 86.50 | 59.40 | 35.80 |
| 5 | [Innata-0-WAM](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/innata-0-wam_2026_11_30.md>) | BAAI | WAM | 61.00 | 87.00 | 62.90 | 29.80 |
| 6 | [WorldDreamer v5](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/worlddreamer_v5_2026_10_10.md>) | World Agents | WAM | 57.50 | 82.00 | 56.00 | 31.30 |
| 7 | [Xiaomi-Robotics-1](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/Xiaomi-Robotics_2026_07_08.md>) | Xiaomi Robotics | VLA | 57.40 | 80.20 | 57.10 | 32.10 |
| 8 | [Meituan-Robotics-0](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/Meituan-Robotics-0_2026_10_24.md>) | Meituan Robotics | VLA | 54.80 | 77.60 | 56.90 | 26.90 |
| 9 | [MIRA](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/MIRA_2026_10_28.md>) | Toyota Research Institute | VLA | 54.30 | 80.10 | 51.50 | 28.10 |
| 10 | [LoopWAM](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/LoopWAM_2026_10_20.md>) | LoopWAM Team | WAM | 48.50 | 78.00 | 48.30 | 15.40 |
| 11 | [ProWAM](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/ProWAM_2026-09-30.md>) | Meta | WAM | 48.10 | 76.00 | 46.50 | 18.20 |
| 12 | [PatchWAM](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/PatchWAM_2026_09_29.md>) | PatchWAM Team | WAM | 47.60 | 78.70 | 46.40 | 13.80 |
| 13 | [ABot-M0.5](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/abot-m0.5_2026_06_29.md>) | AMAP CV Lab | WAM | 40.30 | 75.60 | 37.70 | 3.30 |
| 14 | [PRTS](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/PRTS-2026_08_18.md>) | TeleAI | VLA | 39.60 | 66.30 | 30.30 | 18.80 |
| 15 | [RLDX-1](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/rldx-1_2026_05_20.md>) | RLWRLD | VLA | 36.00 | 67.60 | 27.90 | 8.50 |
| 16 | [WorldDreamer](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/worlddreamer_2026_06_20.md>) | World Agents | WAM | 35.30 | 66.30 | 26.70 | 9.00 |
| 17 | [GR00T N1.7](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/gr00t_n1.7_2026_12_10.md>) | RoboCasa Team | VLA | 29.80 | 65.40 | 13.50 | 6.00 |
| 18 | [GR00T N1.5](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/gr00t_n1.5_2026_05_19.md>) | RoboCasa Team | VLA | 23.90 | 50.70 | 14.80 | 2.70 |
| 19 | [LY-GWM-RoboCasa](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/ly_gwm_robocasa_human300_2026_09_20.md>) | SEIN-LYGWM | VLA + WM | 23.60 | 48.30 | 16.30 | 3.10 |
| 20 | [GR00T N1.6](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/gr00t_n1.6_2026_05_14.md>) | RoboCasa Team | VLA | 21.90 | 51.10 | 9.40 | 1.70 |
| 21 | [GigaWorld-Policy 0.1](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/gwp01_2026_05_11.md>) | GigaAI | WAM | 20.70 | 44.40 | 11.80 | 2.90 |
| 22 | [π0.5](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/pi05_2026-04-02.md>) | RoboCasa Team | VLA | 16.90 | 39.60 | 7.10 | 1.20 |
| 23 | [π0](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/pi0_2026-04-02.md>) | RoboCasa Team | VLA | 14.80 | 34.60 | 6.10 | 1.10 |
| 24 | [Diffusion Policy](<https://github.com/robocasa-benchmark/leaderboard/blob/main/submissions_md/dp_2026_04_02.md>) | RoboCasa Team | Visuomotor | 6.10 | 15.70 | 0.20 | 1.30 |

## RoboDojo · 仿真

仅统计包含 Open 的完整仿真评测。分项展示 Score，成功率单独列出。不混入缺少开放任务的 Agent 赛道。

[官方来源](<https://robodojo-benchmark.com/leaderboard?bench=sim>) · 来源更新 2027-01-02 · 最近采集成功 2027-01-02

| 排名 | 方法 | 提交方 | 条件 | 综合分 | 成功率 % | 泛化 | 精度 | 长程 | 记忆 | 开放任务 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Pelican-Unify 2.0 | X-Humanoid | — | 53.64 | 47.75 | 56.93 | 49.61 | 59.36 | 79.08 | 23.22 |
| 2 | WALL-OSS-1.0-lite | X Square Robot | — | 52.15 | 45.57 | 55.72 | 48.00 | 55.94 | 76.55 | 24.53 |
| 3 | PhysBrain-1.5-VLA-3B | DeepCybo | — | 50.47 | 45.78 | 51.71 | 52.25 | 55.78 | 64.25 | 28.35 |
| 4 | XIAOYU-AtomWAM | XIAOYUAI | — | 50.28 | 43.62 | 56.87 | 49.50 | 55.20 | 60.74 | 29.09 |
| 5 | HWM-0 | Horizon Robotics | — | 48.15 | 41.29 | 43.50 | 41.75 | 61.12 | 65.12 | 29.28 |
| 6 | EffectWAM-Preview | iFLYTEK | — | 47.45 | 41.97 | 40.19 | 45.97 | 63.68 | 70.37 | 17.02 |
| 7 | GigaBrain-0.8-WAM-Preview | GigaAI | — | 45.38 | 39.43 | 53.51 | 42.82 | 52.04 | 55.28 | 23.25 |
| 8 | WALL-WM-2.0-Preview | X Square Robot | — | 44.80 | 38.51 | 46.01 | 44.70 | 57.58 | 69.68 | 6.02 |
| 9 | Era0 | RobotEra | — | 43.80 | 38.58 | 47.87 | 43.26 | 50.16 | 57.70 | 20.03 |
| 10 | WorldScape Policy 2.5-Preview | Manifold AI | — | 42.45 | 36.05 | 42.47 | 44.26 | 44.55 | 62.94 | 18.03 |
| 11 | Motubrain 2.0 | Motubrain | — | 41.28 | 33.91 | 46.62 | 44.90 | 55.06 | 53.23 | 6.61 |
| 12 | VPP2 | RobotEra | — | 39.26 | 32.26 | 36.39 | 43.03 | 56.28 | 56.01 | 4.61 |
| 13 | Bagel-Robotics-1 | Bagel Labs | — | 38.65 | 31.91 | 35.52 | 42.65 | 53.94 | 57.21 | 3.93 |
| 14 | Era0-Preview | RobotEra | — | 38.63 | 33.52 | 42.55 | 38.23 | 48.98 | 55.17 | 8.21 |
| 15 | ARE-WAM-Preview | ARE-WAM Team | — | 36.08 | 30.23 | 28.26 | 38.12 | 44.95 | 67.34 | 1.75 |
| 16 | Awomo-0.5 | Awomo | — | 35.34 | 29.64 | 30.31 | 39.65 | 40.36 | 42.27 | 24.09 |
| 17 | SANA-Robot | NVIDIA | — | 34.31 | 27.09 | 26.61 | 38.33 | 48.68 | 52.73 | 5.21 |
| 18 | Simate-beta | Simate | — | 33.95 | 27.96 | 35.09 | 34.35 | 57.84 | 33.33 | 9.12 |
| 19 | Rex-M1 Preview | FT Lab &amp; VisIncept | — | 33.79 | 27.44 | 34.05 | 32.82 | 46.89 | 48.53 | 6.67 |
| 20 | HWM-0 Preview | Horizon Robotics | — | 32.81 | 27.17 | 27.00 | 37.60 | 46.02 | 46.91 | 6.55 |
| 21 | VPP2-Preview | RobotEra | — | 31.40 | 25.62 | 31.34 | 33.75 | 35.31 | 50.78 | 5.83 |
| 22 | InternW0-Δ | Shanghai AI Lab | — | 30.77 | 23.91 | 30.09 | 31.98 | 46.29 | 34.67 | 10.84 |
| 23 | Liber-0 Preview | LiberAI | — | 30.74 | 25.52 | 24.99 | 38.28 | 45.98 | 37.77 | 6.68 |
| 24 | UniWAVE | HKUST | — | 30.13 | 24.71 | 24.85 | 35.12 | 46.78 | 42.05 | 1.84 |
| 25 | Liber-0 Lite | LiberAI | — | 29.24 | 24.23 | 25.36 | 36.60 | 45.50 | 35.68 | 3.06 |
| 26 | DM0.5 | Dexmal | — | 24.90 | 19.34 | 15.78 | 24.82 | 33.70 | 47.74 | 2.43 |
| 27 | Meituan-Robotics-0 | Meituan Robotics | — | 21.68 | 15.73 | 16.31 | 21.24 | 27.07 | 39.52 | 4.28 |
| 28 | ME-Brain-1.0 | Li Auto Inc. | — | 21.67 | 15.99 | 21.81 | 24.23 | 32.96 | 23.53 | 5.83 |
| 29 | GalaxeaVLA (G0.5) | Galaxea AI | — | 20.23 | 14.88 | 18.46 | 28.25 | 44.12 | 8.61 | 1.73 |
| 30 | Xiaomi-Robotics-1 | Xiaomi Robotics | — | 20.07 | 13.93 | 23.55 | 26.69 | 38.39 | 7.81 | 3.94 |
| 31 | MachEmbodied-U0 | Li Auto Inc. | — | 17.78 | 11.51 | 16.08 | 24.20 | 36.66 | 8.16 | 3.78 |
| 32 | OpenWAM-α | OpenWAM Team | — | 17.18 | 11.92 | 20.71 | 18.45 | 34.93 | 10.41 | 1.41 |
| 33 | EWAM | EWAM Team | — | 15.20 | 9.37 | 15.12 | 22.15 | 30.23 | 7.39 | 1.12 |
| 34 | HWM-CogWAM | Horizon Robotics | — | 14.34 | 10.34 | 12.78 | 20.54 | 27.35 | 8.18 | 2.86 |
| 35 | Hy-Embodied-0.5-VLA | Tencent Robotics X | — | 13.07 | 8.80 | 11.78 | 13.81 | 25.74 | 13.37 | 0.65 |
| 36 | KinRT | IIGroup | — | 13.02 | 8.80 | 14.02 | 15.65 | 26.40 | 4.82 | 4.23 |
| 37 | ResWAM | OPTML | — | 12.67 | 8.87 | 8.12 | 19.03 | 25.78 | 8.93 | 1.48 |
| 38 | SimpleMemVLA | SimpleMemVLA Team | — | 12.58 | 9.27 | 6.36 | 7.42 | 14.58 | 33.71 | 0.85 |
| 39 | Spatial Forcing | OpenHelix Robotics | — | 12.38 | 8.04 | 14.12 | 17.32 | 23.26 | 5.43 | 1.78 |
| 40 | Pi-05 | RoboDojo Team | — | 11.44 | 6.93 | 13.38 | 12.40 | 23.54 | 5.89 | 1.98 |
| 41 | InternVLA-A1.5 | InternVLA Team | — | 11.15 | 7.14 | 10.36 | 15.23 | 23.80 | 4.93 | 1.43 |
| 42 | StarVLA-PI\_v3 | StarVLA Team | — | 10.81 | 7.51 | 11.22 | 17.77 | 18.46 | 4.59 | 2.03 |
| 43 | VLAct | StarVLA Team | — | 10.65 | 7.58 | 9.54 | 20.57 | 20.12 | 0.66 | 2.37 |
| 44 | X-VLA | RoboDojo Team | — | 10.13 | 6.52 | 10.47 | 18.32 | 16.53 | 4.76 | 0.55 |
| 45 | MolmoAct2 | MolmoAct2 Team | — | 8.99 | 5.03 | 8.53 | 10.92 | 15.20 | 5.53 | 4.75 |
| 46 | StarVLA-GR00T | StarVLA Team | — | 8.25 | 4.67 | 7.96 | 9.56 | 16.18 | 5.60 | 1.95 |
| 47 | StarVLA-OFT | StarVLA Team | — | 8.18 | 4.82 | 7.41 | 16.08 | 14.28 | 1.74 | 1.41 |
| 48 | X-WAM | X-WAM Team | — | 7.69 | 3.83 | 7.39 | 6.72 | 17.47 | 6.32 | 0.57 |
| 49 | Xiaomi-Robotics-0 | RoboDojo Team | — | 6.93 | 4.18 | 7.43 | 8.42 | 13.51 | 5.07 | 0.22 |
| 50 | StarVLA | RoboDojo Team | — | 6.40 | 3.24 | 3.94 | 9.90 | 14.15 | 3.34 | 0.67 |
| 51 | GigaWorld-Policy-0 | RoboDojo Team | — | 6.20 | 3.27 | 5.35 | 6.15 | 15.51 | 3.46 | 0.54 |
| 52 | GalaxeaVLA (G0) | RoboDojo Team | — | 5.82 | 2.96 | 4.54 | 8.10 | 12.60 | 3.17 | 0.70 |
| 53 | LingBot-VLA | RoboDojo Team | — | 5.50 | 2.96 | 6.72 | 5.33 | 10.89 | 3.82 | 0.72 |
| 54 | EventVLA | SJTU ScaleLab | — | 4.97 | 2.81 | 3.95 | 10.13 | 5.05 | 4.92 | 0.80 |
| 55 | AHA-WAM | SJTU ScaleLab | — | 4.82 | 2.39 | 5.79 | 5.86 | 8.61 | 2.97 | 0.88 |
| 56 | ABot-M0 | RoboDojo Team | — | 3.67 | 1.73 | 5.73 | 5.50 | 3.96 | 2.44 | 0.72 |
| 57 | Fast-WAM | RoboDojo Team | — | 3.48 | 2.03 | 2.34 | 1.96 | 9.14 | 3.55 | 0.42 |
| 57 | Pi-0 | RoboDojo Team | — | 3.48 | 1.53 | 3.95 | 3.56 | 6.19 | 3.47 | 0.25 |
| 59 | GROOT-N1.7 | RoboDojo Team | — | 2.85 | 1.31 | 2.16 | 2.54 | 8.30 | 1.06 | 0.18 |
| 60 | InternVLA-A1 | RoboDojo Team | — | 2.48 | 1.08 | 2.87 | 3.00 | 4.79 | 1.58 | 0.17 |
| 61 | SmolVLA (Single Task) | RoboDojo Team | — | 1.82 | 0.85 | 1.69 | 2.87 | 1.22 | 3.35 | 0.00 |
| 62 | LDA-1B | RoboDojo Team | — | 1.66 | 0.54 | 0.81 | 3.33 | 1.98 | 2.11 | 0.08 |
| 63 | ACT (Single Task) | RoboDojo Team | — | 1.08 | 0.47 | 0.69 | 0.85 | 1.73 | 2.15 | 0.00 |
| 64 | GO-1 | RoboDojo Team | — | 0.99 | 0.53 | 1.59 | 1.45 | 1.13 | 0.70 | 0.08 |
| 65 | H-RDT | RoboDojo Team | — | 0.67 | 0.12 | 0.49 | 0.41 | 2.23 | 0.12 | 0.08 |
| 66 | RDT | RoboDojo Team | — | 0.51 | 0.13 | 0.56 | 0.38 | 1.13 | 0.49 | 0.00 |
| 67 | DM0 | RoboDojo Team | — | 0.45 | 0.05 | 0.49 | 0.61 | 0.97 | 0.20 | 0.00 |
| 68 | Dexora-1B | RoboDojo Team | — | 0.38 | 0.02 | 0.49 | 0.49 | 0.82 | 0.12 | 0.01 |
| 69 | A1 | RoboDojo Team | — | 0.28 | 0.02 | 0.16 | 0.09 | 1.07 | 0.00 | 0.08 |
| 70 | Spirit v1.5 | RoboDojo Team | — | 0.23 | 0.14 | 0.80 | 0.03 | 0.11 | 0.22 | 0.00 |
| 71 | TinyVLA | RoboDojo Team | — | 0.22 | 0.07 | 0.04 | 0.05 | 0.67 | 0.11 | 0.25 |
| 72 | OpenVLA-OFT | RoboDojo Team | — | 0.21 | 0.02 | 0.05 | 0.20 | 0.70 | 0.00 | 0.08 |

## RoboDojo · 真机

在三种机械臂上开展实机评测。各机型展示 Score，成功率单独列出。

[官方来源](<https://robodojo-benchmark.com/leaderboard>) · 来源更新 2027-01-02 · 最近采集成功 2027-01-02

| 排名 | 方法 | 提交方 | 条件 | 综合分 | 成功率 % | ARX X5 | Piper | Piper X |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | SLA-Preview | HKUST(GZ) &amp; OLA | — | 42.33 | 33.89 | 50.33 | 60.33 | 16.33 |
| 2 | MWA-Phoenix | Anyverse &amp; OpenPhoenix | — | 41.61 | 30.00 | 48.00 | 45.83 | 31.00 |
| 3 | InternW0-Δ | Shanghai AI Lab | — | 38.90 | 31.70 | 59.70 | 39.30 | 17.80 |
| 4 | OpenWAM-α | OpenWAM Team | — | 37.60 | 24.40 | 39.00 | 46.70 | 27.20 |
| 5 | Pi-05 | RoboDojo Team | — | 22.90 | 12.80 | 27.70 | 32.00 | 9.10 |
| 6 | InternVLA-A1 | RoboDojo Team | — | 12.00 | 7.20 | 10.00 | 23.20 | 2.70 |
| 7 | GalaxeaVLA (G0) | RoboDojo Team | — | 9.00 | 4.40 | 3.40 | 22.00 | 1.70 |
| 8 | Xiaomi-Robotics-0 | RoboDojo Team | — | 7.90 | 3.90 | 15.00 | 7.60 | 1.20 |
| 9 | X-VLA | RoboDojo Team | — | 7.60 | 3.30 | 6.80 | 15.90 | 0.10 |
| 10 | GROOT-N1.7 | RoboDojo Team | — | 5.90 | 1.70 | 9.30 | 6.80 | 1.40 |
| 11 | Pi-0 | RoboDojo Team | — | 5.80 | 1.70 | 8.10 | 9.00 | 0.30 |
| 12 | StarVLA | RoboDojo Team | — | 4.10 | 1.70 | 0.00 | 12.00 | 0.50 |
| 13 | Spirit v1.5 | RoboDojo Team | — | 1.60 | 0.60 | 0.00 | 4.00 | 0.70 |
| 14 | DM0 | RoboDojo Team | — | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
