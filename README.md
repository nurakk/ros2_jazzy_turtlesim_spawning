# ROS 2 Jazzy – TurtleSim Spawning and Autonomous Following

## 1. Project Overview

This project demonstrates turtle spawning, teleoperation, and autonomous leader–follower behaviour using ROS 2 Jazzy and Python.

The project uses two turtles:
- **Turtle 1:** Leader turtle, controlled manually using the keyboard.
- **Turtle 2:** Follower turtle, which automatically follows the leader.

The project demonstrates ROS 2 topics, services, publishers, subscribers, and node communication using rqt_graph.

## 2. Software Requirements

| Software | Version |
|---|---|
| Operating System | Ubuntu 24.04 LTS |
| ROS 2 | Jazzy Jalisco |
| Programming Language | Python 3 |
| Build System | Colcon |
| Simulation | TurtleSim |
| Visualization | rqt_graph |

## 3. ROS 2 Environment Setup

Source the ROS 2 Jazzy environment:

```bash
source /opt/ros/jazzy/setup.bash
```

This command loads the ROS 2 environment into the current terminal.

Check the ROS 2 installation:

```bash
ros2 --version
```

Check available ROS 2 packages:

```bash
ros2 pkg list
```

## 4. Install Required Packages

Install TurtleSim:

```bash
sudo apt update
sudo apt install ros-jazzy-turtlesim
```

Install rqt_graph:

```bash
sudo apt install ros-jazzy-rqt-graph
```

Install Colcon:

```bash
sudo apt install python3-colcon-common-extensions
```

These packages provide the simulation environment, ROS graph visualization, and workspace build functionality.

## 5. Create ROS 2 Workspace

Create a workspace named `exp4`:

```bash
mkdir -p ~/exp4/src
```

Explanation:
- `mkdir`: Creates a directory.
- `-p`: Creates parent directories if they do not exist.
- `~/exp4`: Creates the workspace.
- `src`: Stores ROS 2 packages.

Navigate to the workspace:

```bash
cd ~/exp4
```

## 6. Create a Python Package

Create a package named `tsim`:

```bash
ros2 pkg create tsim --build-type ament_python --dependencies rclpy turtlesim geometry_msgs
```

Explanation:

- `ros2 pkg create`: Creates a ROS 2 package.
- `tsim`: Package name.
- `--build-type ament_python`: Creates a Python-based ROS 2 package.
- `rclpy`: ROS 2 Python client library.
- `turtlesim`: Provides TurtleSim interfaces.
- `geometry_msgs`: Provides velocity message types.

Navigate to the package:

```bash
cd ~/exp4/src/tsim
```

## 7. Package Directory Structure

The package structure is:

```text
exp4/
│
├── src/
│   └── tsim/
│       ├── package.xml
│       ├── setup.py
│       ├── setup.cfg
│       │
│       ├── resource/
│       │   └── tsim
│       │
│       ├── test/
│       │
│       └── tsim/
│           ├── __init__.py
│           └── spawn.py
│
├── build/
├── install/
└── log/
```

Important files:

- `package.xml`: Defines package information and dependencies.
- `setup.py`: Configures Python package installation and executable entry points.
- `setup.cfg`: Defines executable installation locations.
- `spawn.py`: Contains the turtle spawning and follower implementation.
- `__init__.py`: Identifies the Python directory as a package.

## 8. Create Python Node

Navigate to the Python package directory:

```bash
cd ~/exp4/src/tsim/tsim
```

Create the Python file:

```bash
touch spawn.py
```

Open the file:

```bash
gedit spawn.py
```

The `spawn.py` file contains the Python implementation for the autonomous turtle-following node.

The implementation uses:

- ROS 2 node creation.
- Pose subscription for Turtle 1.
- Pose subscription for Turtle 2.
- Velocity command publishing.
- Leader–follower behaviour.

### ROS 2 Communication Interfaces

| Interface | Purpose |
|---|---|
| `/turtle1/pose` | Reads the leader turtle position |
| `/turtle2/pose` | Reads the follower turtle position |
| `/turtle2/cmd_vel` | Sends velocity commands to the follower |
| `/spawn` | Spawns a new turtle |

## 9. Configure setup.py

Navigate to the package directory:

```bash
cd ~/exp4/src/tsim
```

Open `setup.py`:

```bash
gedit setup.py
```

Configure the executable entry point:

```python
entry_points={
    'console_scripts': [
        'turtle_follow = tsim.spawn:main',
    ],
},
```

Explanation:

- `console_scripts`: Registers executable ROS 2 commands.
- `turtle_follow`: Executable name.
- `tsim.spawn`: Python module.
- `main`: Main function executed when the node starts.

This allows the Python program to be executed using:

```bash
ros2 run tsim turtle_follow
```

## 10. Build the ROS 2 Package

Navigate to the workspace:

```bash
cd ~/exp4
```

Source ROS 2 Jazzy:

```bash
source /opt/ros/jazzy/setup.bash
```

Build the package:

```bash
colcon build
```

Explanation:

`colcon build` compiles and installs the ROS 2 packages available in the workspace.

To build only the `tsim` package:

```bash
colcon build --packages-select tsim
```

Source the newly built workspace:

```bash
source install/setup.bash
```

Verify package installation:

```bash
ros2 pkg list | grep tsim
```

## 11. Execute the TurtleSim Experiment

Use separate terminals for the following operations.

### Terminal 1: Launch TurtleSim

Source ROS 2 and the workspace:

```bash
source /opt/ros/jazzy/setup.bash
source ~/exp4/install/setup.bash
```

Launch TurtleSim:

```bash
ros2 run turtlesim turtlesim_node
```

This opens the TurtleSim simulation window with the default turtle.

### Terminal 2: Spawn Turtle 2

Source the environment:

```bash
source /opt/ros/jazzy/setup.bash
```

Execute the spawn service:

```bash
ros2 service call /spawn turtlesim/srv/Spawn "{x: 2.0, y: 2.0, theta: 0.0, name: 'turtle2'}"
```

Explanation:

- `/spawn`: TurtleSim spawning service.
- `turtlesim/srv/Spawn`: Service interface.
- `x`: Initial horizontal position.
- `y`: Initial vertical position.
- `theta`: Initial orientation.
- `name`: Name assigned to the new turtle.

Turtle 2 will appear in the simulation window.

### Terminal 3: Control Turtle 1

Source ROS 2:

```bash
source /opt/ros/jazzy/setup.bash
```

Launch keyboard teleoperation:

```bash
ros2 run turtlesim turtle_teleop_key
```

Use the keyboard arrow keys to control Turtle 1.

### Terminal 4: Execute Autonomous Following

Source ROS 2 and the workspace:

```bash
source /opt/ros/jazzy/setup.bash
source ~/exp4/install/setup.bash
```

Execute the follower node:

```bash
ros2 run tsim turtle_follow
```

Turtle 2 receives the position information of Turtle 1 and automatically follows it.

## 12. Visualize ROS 2 Communication Using rqt_graph

rqt_graph is a graphical tool used to visualize ROS 2 nodes, topics, and communication connections.

Install the package if required:

```bash
sudo apt install ros-jazzy-rqt-graph
```

Launch rqt_graph:

```bash
ros2 run rqt_graph rqt_graph
```

Alternatively:

```bash
rqt_graph
```

The graph helps visualize the communication between the following nodes:

- TurtleSim node.
- Keyboard teleoperation node.
- Turtle-following node.

### Check Active ROS 2 Nodes

```bash
ros2 node list
```

### Check Available Topics

```bash
ros2 topic list
```

### Check Topic Information

```bash
ros2 topic info /turtle1/pose
```

```bash
ros2 topic info /turtle2/pose
```

```bash
ros2 topic info /turtle2/cmd_vel
```

### Monitor Turtle Position

```bash
ros2 topic echo /turtle1/pose
```

```bash
ros2 topic echo /turtle2/pose
```

These commands display the position and orientation information published by the respective turtles.

## 13. Troubleshooting

### Problem 1: ROS 2 Command Not Found

Execute:

```bash
source /opt/ros/jazzy/setup.bash
```

### Problem 2: Package Not Found

Navigate to the workspace:

```bash
cd ~/exp4
```

Rebuild:

```bash
colcon build --packages-select tsim
```

Source the workspace:

```bash
source install/setup.bash
```

### Problem 3: Executable Not Found

Check the executable configuration in `setup.py`.

Ensure the entry point is:

```python
'turtle_follow = tsim.spawn:main',
```

Rebuild the package:

```bash
cd ~/exp4
colcon build --packages-select tsim
source install/setup.bash
```

### Problem 4: rqt_graph Qt Warning

If the following warning appears:

```text
QSocketNotifier: Can only be used with threads started with QThread
```

Check Qt environment variables:

```bash
echo $QT_QPA_PLATFORM_PLUGIN_PATH
echo $QT_PLUGIN_PATH
```

Clear potentially conflicting variables:

```bash
unset QT_QPA_PLATFORM_PLUGIN_PATH
unset QT_PLUGIN_PATH
```

Try launching again:

```bash
rqt_graph
```

## 14. Important ROS 2 Commands Reference

| Command | Purpose |
|---|---|
| `source /opt/ros/jazzy/setup.bash` | Loads ROS 2 Jazzy |
| `mkdir -p ~/exp4/src` | Creates workspace directories |
| `cd ~/exp4` | Navigates to workspace |
| `ros2 pkg create` | Creates a ROS 2 package |
| `colcon build` | Builds workspace |
| `source install/setup.bash` | Loads workspace packages |
| `ros2 pkg list` | Lists installed packages |
| `ros2 node list` | Lists active nodes |
| `ros2 topic list` | Lists available topics |
| `ros2 topic echo` | Displays topic messages |
| `ros2 service list` | Lists available services |
| `ros2 service call` | Calls a ROS 2 service |
| `ros2 run` | Executes a ROS 2 node |
| `rqt_graph` | Visualizes ROS communication |

## 15. Expected Outcome

After successfully executing the experiment:

1. TurtleSim opens with Turtle 1.
2. Turtle 2 is spawned using the ROS 2 service.
3. Turtle 1 is controlled manually using keyboard teleoperation.
4. Turtle 2 automatically follows Turtle 1.
5. ROS 2 node and topic communication can be visualized using rqt_graph.

## 16. Technologies Used

- ROS 2 Jazzy
- Python
- Ubuntu 24.04 LTS
- TurtleSim
- rclpy
- geometry_msgs
- turtlesim
- Colcon
- rqt_graph

---

**Project:** ROS 2 Jazzy TurtleSim Spawning and Autonomous Following

**Package:** `tsim`

**Workspace:** `exp4`

**Programming Language:** Python


git init
git add README.md
git commit -m "Add ROS 2 Jazzy TurtleSim project documentation"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ros2_jazzy_turtlesim_spawning.git
git push -u origin main
