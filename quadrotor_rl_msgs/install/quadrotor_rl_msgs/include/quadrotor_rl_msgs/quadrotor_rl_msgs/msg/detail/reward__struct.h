// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/reward.h"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__STRUCT_H_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

// Include directives for member types
// Member 'termination_reason'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/Reward in the package quadrotor_rl_msgs.
typedef struct quadrotor_rl_msgs__msg__Reward
{
  float value;
  bool episode_done;
  rosidl_runtime_c__String termination_reason;
} quadrotor_rl_msgs__msg__Reward;

// Struct for a sequence of quadrotor_rl_msgs__msg__Reward.
typedef struct quadrotor_rl_msgs__msg__Reward__Sequence
{
  quadrotor_rl_msgs__msg__Reward * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} quadrotor_rl_msgs__msg__Reward__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__STRUCT_H_
