// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from quadrotor_rl_msgs:msg/Action.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/action.h"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__STRUCT_H_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

/// Struct defined in msg/Action in the package quadrotor_rl_msgs.
typedef struct quadrotor_rl_msgs__msg__Action
{
  bool use_attitude_mode;
  float roll_cmd;
  float pitch_cmd;
  float yaw_rate_cmd;
  float thrust_cmd;
  float thrust_0;
  float thrust_1;
  float thrust_2;
  float thrust_3;
} quadrotor_rl_msgs__msg__Action;

// Struct for a sequence of quadrotor_rl_msgs__msg__Action.
typedef struct quadrotor_rl_msgs__msg__Action__Sequence
{
  quadrotor_rl_msgs__msg__Action * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} quadrotor_rl_msgs__msg__Action__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__STRUCT_H_
