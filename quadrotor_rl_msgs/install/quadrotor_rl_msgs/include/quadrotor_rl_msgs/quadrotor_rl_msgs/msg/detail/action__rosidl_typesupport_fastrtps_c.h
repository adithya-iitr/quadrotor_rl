// generated from rosidl_typesupport_fastrtps_c/resource/idl__rosidl_typesupport_fastrtps_c.h.em
// with input from quadrotor_rl_msgs:msg/Action.idl
// generated code does not contain a copyright notice
#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_


#include <stddef.h>
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_interface/macros.h"
#include "quadrotor_rl_msgs/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "quadrotor_rl_msgs/msg/detail/action__struct.h"
#include "fastcdr/Cdr.h"

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
bool cdr_serialize_quadrotor_rl_msgs__msg__Action(
  const quadrotor_rl_msgs__msg__Action * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
bool cdr_deserialize_quadrotor_rl_msgs__msg__Action(
  eprosima::fastcdr::Cdr &,
  quadrotor_rl_msgs__msg__Action * ros_message);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
size_t get_serialized_size_quadrotor_rl_msgs__msg__Action(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
size_t max_serialized_size_quadrotor_rl_msgs__msg__Action(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
bool cdr_serialize_key_quadrotor_rl_msgs__msg__Action(
  const quadrotor_rl_msgs__msg__Action * ros_message,
  eprosima::fastcdr::Cdr & cdr);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
size_t get_serialized_size_key_quadrotor_rl_msgs__msg__Action(
  const void * untyped_ros_message,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
size_t max_serialized_size_key_quadrotor_rl_msgs__msg__Action(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment);

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, quadrotor_rl_msgs, msg, Action)();

#ifdef __cplusplus
}
#endif

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__ROSIDL_TYPESUPPORT_FASTRTPS_C_H_
