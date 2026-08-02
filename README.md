# ROS 2自主巡检控制与测试项目

## 项目简介

本项目基于Ubuntu 22.04和ROS 2 Humble开发。当前阶段实现速度指令发布、速度限幅、运行时参数配置、紧急停车以及Gazebo Fortress差速机器人接入。

> 当前处于持续开发阶段。测试结果以`docs/TEST_REPORT.md`中的真实记录为准。

## 当前架构

```text
velocity_publisher
        │ /cmd_vel_raw
        ▼
velocity_limiter
        │ /cmd_vel
        ▼
velocity_monitor
```

接入Gazebo时，将Limiter的`/cmd_vel`重映射到：

```text
/model/vehicle_blue/cmd_vel
```

## ROS 2接口

| 接口 | 类型 | 提供者 | 用途 |
|---|---|---|---|
| `/cmd_vel_raw` | `geometry_msgs/msg/Twist` | `velocity_publisher` | 原始速度输入 |
| `/cmd_vel` | `geometry_msgs/msg/Twist` | `velocity_limiter` | 限幅后的最终速度 |
| `/emergency_stop` | `std_srvs/srv/SetBool` | `velocity_limiter` | 启用或解除紧急停车 |
| `max_linear_speed` | Parameter | `velocity_limiter` | 最大线速度 |
| `max_angular_speed` | Parameter | `velocity_limiter` | 最大角速度 |

## 构建

```bash
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build --symlink-install --packages-select inspection_control
source ~/ros2_ws/install/setup.bash
```

## 启动

```bash
ros2 launch inspection_control inspection_control.launch.py
```

## 核心测试

```bash
ros2 topic echo /cmd_vel_raw
ros2 topic echo /cmd_vel
ros2 param get /velocity_limiter max_linear_speed
ros2 service call /emergency_stop std_srvs/srv/SetBool "{data: true}"
pytest -q src/inspection_control/test/test_velocity_limiter.py
```

## Gazebo接入

官方Demo：

```bash
ros2 launch ros_gz_sim_demos diff_drive.launch.py
```

Limiter接入蓝色车辆时，将输出重映射为：

```text
/cmd_vel → /model/vehicle_blue/cmd_vel
```

## 测试报告

完整测试记录、缺陷和回归结果见：

```text
docs/TEST_REPORT.md
```

## 已知限制

- 当前Limiter没有输入超时看门狗。
- 直接向Gazebo车辆Topic发布消息会绕过Limiter。
- 同一车辆Topic存在多个控制Publisher时，紧急停车不能阻止其他Publisher继续发送非零速度。

## 后续计划

- 创建URDF/Xacro差速机器人模型。
- 增加机器人Description与Bringup软件包。
- 接入SLAM Toolbox和Nav2。
- 增加自动化集成测试与回归报告。
