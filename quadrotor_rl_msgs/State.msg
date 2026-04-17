# quadrotor_rl_msgs/msg/State.msg
# Full observation state published by the env node to be consumed by the RL agent

std_msgs/Header header

# --- Odometry ---
geometry_msgs/Pose pose          # position (x,y,z) + orientation (quaternion)
geometry_msgs/Twist twist        # linear + angular velocity

# --- IMU ---
geometry_msgs/Vector3 linear_acceleration
geometry_msgs/Vector3 angular_velocity

# --- LiDAR (downsampled / processed) ---
# Flattened array of range values from a fixed-size sector scan
float32[] lidar_ranges            # e.g. 360 values, one per degree
float32 lidar_min_range
float32 lidar_max_range

# --- Depth Camera (processed) ---
# Flattened low-res depth image, e.g. 16x16 = 256 floats
float32[] depth_map               # row-major, in metres
uint32 depth_width
uint32 depth_height

# --- Goal info ---
geometry_msgs/Point goal_position
float32 distance_to_goal
float32 heading_error             # radians, signed

# --- Meta ---
bool collision_detected
float32 flight_time               # seconds since episode start
