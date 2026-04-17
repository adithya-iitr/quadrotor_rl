# quadrotor_rl_msgs/msg/Reward.msg
std_msgs/Header header

float32 total_reward
float32 goal_progress_reward
float32 goal_reached_reward
float32 collision_penalty
float32 proximity_penalty
float32 altitude_penalty
float32 smoothness_reward
float32 heading_reward
float32 time_penalty

bool episode_done
bool goal_reached
bool collision_occurred
uint32 step_count
