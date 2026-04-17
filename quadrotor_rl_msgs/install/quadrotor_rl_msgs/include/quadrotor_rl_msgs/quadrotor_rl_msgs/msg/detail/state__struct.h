// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from quadrotor_rl_msgs:msg/State.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/state.h"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__STRUCT_H_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

// Constants defined in the message

/// Struct defined in msg/State in the package quadrotor_rl_msgs.
typedef struct quadrotor_rl_msgs__msg__State
{
  float relative_goal[3];
  float velocity[3];
  float orientation[4];
  float angular_velocity[3];
  float lidar_distances[4];
} quadrotor_rl_msgs__msg__State;

// Struct for a sequence of quadrotor_rl_msgs__msg__State.
typedef struct quadrotor_rl_msgs__msg__State__Sequence
{
  quadrotor_rl_msgs__msg__State * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} quadrotor_rl_msgs__msg__State__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__STRUCT_H_
