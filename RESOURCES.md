# 数据集与评测基准

[打开检索网站](https://gyongz.github.io/awesome-embodied-research/?tab=datasets) · [分项排行榜](LEADERBOARDS.md)

精选项目由维护者整理。相关论文按标题和英文摘要中的名称匹配，可能包含同名项目。使用前请查阅各项目的许可与访问要求。

## 数据集

| 项目 | 环境和方向 | 用途 | 入口 |
| --- | --- | --- | --- |
| [Open X-Embodiment](<https://robotics-transformer-x.github.io/>) | 真机 · 跨本体学习 | 将多个机构的机器人操作数据整理到统一接口，适合比较不同机械臂上的策略迁移。各子集的相机、控制频率和使用条款不同。 | [使用说明](<https://github.com/google-deepmind/open_x_embodiment>) · [1 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=Open+X-Embodiment>) |
| [DROID](<https://droid-dataset.github.io/>) | 真机 · 操作学习 | 在 564 个场景中收集约 7.6 万条机器人示范，适合研究不同房间、物体和操作者之间的泛化。 | [使用说明](<https://droid-dataset.github.io/droid/>) · [24 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=DROID>) |
| [AgiBot World Alpha](<https://agibot-world.com/>) | 真机 · 双臂操作 | 智元公开的真实机器人操作数据，覆盖多种生活与工业场景。可按任务查看观测记录与机器人动作。 | [使用说明](<https://huggingface.co/datasets/agibot-world/AgiBotWorld-Alpha>) · [1 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=AgiBot+World+Alpha>) |
| [BridgeData V2](<https://github.com/rail-berkeley/bridge_data_v2>) | 真机 · 操作学习 | 使用 WidowX 机械臂采集的多任务操作轨迹，可用于条件模仿学习和跨场景迁移。仓库提供数据下载与训练说明。 | 见项目页 |
| [RH20T](<https://rh20t.github.io/>) | 真机 · 跨本体学习 | 提供机器人操作轨迹和人类示范，便于对齐视觉、力觉和运动信息，研究从少量示范学习新技能。 | [2 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=RH20T>) |
| [Ego4D](<https://ego4d-data.org/>) | 人类示范 · 第一视角 | 跨地区采集的第一视角日常活动视频，适合研究物体交互、动作预判和长期记忆。使用前需按官方流程申请。 | 见项目页 |
| [UMI](<https://umi-gripper.github.io/>) | 人类示范 · 操作学习 | 用手持夹爪记录人在真实场景中的操作过程，将示范转到机器人上执行。项目提供数据集、采集工具与策略实现。 | [使用说明](<https://github.com/real-stanford/universal_manipulation_interface>) · [12 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=UMI>) |
| [GR00T X-Embodiment Sim](<https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim>) | 仿真 · 跨本体学习 | NVIDIA 发布的跨本体操作仿真数据，用于对照机器人构型变化时的任务表现。数据格式和使用许可见数据卡。 | 见项目页 |
| [PushT](<https://huggingface.co/datasets/lerobot/pusht>) | 仿真 · 操作学习 | 在二维平面中推动 T 形物体到指定位置。适合快速检查模仿学习的数据管线、动作预测和策略执行。 | [16 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=PushT>) |
| [GR00T Teleop Sim](<https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-Teleop-Sim>) | 仿真 · 操作学习 | NVIDIA 公开的遥操作仿真示范，可用于研究从操作者轨迹学习机器人控制。具体任务与文件组织见数据卡。 | 见项目页 |

## 评测基准

| 项目 | 环境和方向 | 用途 | 入口 |
| --- | --- | --- | --- |
| [RoboTwin 2.0](<https://robotwin-platform.github.io/>) | 仿真 · 双臂操作 | 在 50 个操作任务中比较标准环境与随机化环境的成功率。联合训练用同一策略完成全部任务，单任务微调则为每个任务单独训练。 | [使用说明](<https://github.com/RoboTwin-Platform/RoboTwin>) · [158 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=RoboTwin+2.0>) · [看榜单](<https://gyongz.github.io/awesome-embodied-research/?tab=boards&board=twin>) |
| [RoboCasa365](<https://robocasa.ai/>) | 仿真 · 移动操作 | 厨房场景中的多任务学习评测。当前榜单选取 50 个任务，分别报告原子任务、已见组合和未见组合的表现。 | [使用说明](<https://github.com/robocasa/robocasa>) · [82 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=RoboCasa365>) · [看榜单](<https://gyongz.github.io/awesome-embodied-research/?tab=boards&board=casa>) |
| [RoboDojo](<https://robodojo-benchmark.com/>) | 仿真与真机 · 操作学习 | 仿真侧考察泛化、精度、长程、记忆和开放任务，真机侧比较不同机械臂。Score 和任务成功率分别统计。 | [65 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=RoboDojo>) · [看榜单](<https://gyongz.github.io/awesome-embodied-research/?tab=boards&board=sim>) |
| [LIBERO](<https://libero-project.github.io/>) | 仿真 · 操作学习 | 语言条件操作与持续学习基准，按空间关系、目标物体、任务目标和长程操作等任务集分析策略的迁移与遗忘。 | [使用说明](<https://github.com/Lifelong-Robot-Learning/LIBERO>) · [361 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=LIBERO>) |
| [BEHAVIOR-1K](<https://behavior.stanford.edu/>) | 仿真 · 移动操作 | 覆盖 1,000 种家庭活动，强调长程规划、物体状态变化和复杂场景交互。复现时应记录挑战赛年份与任务子集。 | [使用说明](<https://github.com/StanfordVL/BEHAVIOR-1K>) · [10 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=BEHAVIOR-1K>) |
| [Habitat](<https://aihabitat.org/>) | 仿真 · 具身导航 | 支持目标导航、物体重排和移动操作。导航可同时查看成功率和路径效率，比较时需保持任务和场景划分一致。 | [使用说明](<https://github.com/facebookresearch/habitat-lab>) · [5 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=Habitat>) |
| [CALVIN](<https://github.com/mees/calvin>) | 仿真 · 操作学习 | 根据连续自然语言指令执行多步操作，常用连续完成的平均任务数比较长程执行与未见环境泛化能力。 | [27 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=CALVIN>) |
| [RLBench](<https://github.com/stepjam/RLBench>) | 仿真 · 操作学习 | 结合机器人操作任务、变化条件和可生成的示范，适合验证视觉策略的多任务表现与样本效率。 | [10 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=RLBench>) |
| [ManiSkill](<https://www.maniskill.ai/>) | 仿真 · 操作学习 | 并行物理仿真中的机器人技能评测，支持强化学习与模仿学习。不同版本的场景、控制方式需分别对照。 | [使用说明](<https://github.com/mani-skill/ManiSkill>) · [14 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=ManiSkill>) |
| [SimplerEnv](<https://github.com/simpler-env/SimplerEnv>) | 仿真 · 跨本体学习 | 在仿真中重建真实机器人场景，用于比较视觉匹配和环境变体下的策略表现，研究仿真结果与真机执行的相关性。 | [21 篇相关论文](<https://gyongz.github.io/awesome-embodied-research/?ref=SimplerEnv>) |
