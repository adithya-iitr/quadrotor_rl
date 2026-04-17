// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from quadrotor_rl_msgs:msg/State.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "quadrotor_rl_msgs/msg/detail/state__rosidl_typesupport_introspection_c.h"
#include "quadrotor_rl_msgs/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "quadrotor_rl_msgs/msg/detail/state__functions.h"
#include "quadrotor_rl_msgs/msg/detail/state__struct.h"


#ifdef __cplusplus
extern "C"
{
#endif

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  quadrotor_rl_msgs__msg__State__init(message_memory);
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_fini_function(void * message_memory)
{
  quadrotor_rl_msgs__msg__State__fini(message_memory);
}

size_t quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__relative_goal(
  const void * untyped_member)
{
  (void)untyped_member;
  return 3;
}

const void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__relative_goal(
  const void * untyped_member, size_t index)
{
  const float * member =
    (const float *)(untyped_member);
  return &member[index];
}

void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__relative_goal(
  void * untyped_member, size_t index)
{
  float * member =
    (float *)(untyped_member);
  return &member[index];
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__relative_goal(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const float * item =
    ((const float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__relative_goal(untyped_member, index));
  float * value =
    (float *)(untyped_value);
  *value = *item;
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__relative_goal(
  void * untyped_member, size_t index, const void * untyped_value)
{
  float * item =
    ((float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__relative_goal(untyped_member, index));
  const float * value =
    (const float *)(untyped_value);
  *item = *value;
}

size_t quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__velocity(
  const void * untyped_member)
{
  (void)untyped_member;
  return 3;
}

const void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__velocity(
  const void * untyped_member, size_t index)
{
  const float * member =
    (const float *)(untyped_member);
  return &member[index];
}

void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__velocity(
  void * untyped_member, size_t index)
{
  float * member =
    (float *)(untyped_member);
  return &member[index];
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__velocity(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const float * item =
    ((const float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__velocity(untyped_member, index));
  float * value =
    (float *)(untyped_value);
  *value = *item;
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__velocity(
  void * untyped_member, size_t index, const void * untyped_value)
{
  float * item =
    ((float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__velocity(untyped_member, index));
  const float * value =
    (const float *)(untyped_value);
  *item = *value;
}

size_t quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__orientation(
  const void * untyped_member)
{
  (void)untyped_member;
  return 4;
}

const void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__orientation(
  const void * untyped_member, size_t index)
{
  const float * member =
    (const float *)(untyped_member);
  return &member[index];
}

void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__orientation(
  void * untyped_member, size_t index)
{
  float * member =
    (float *)(untyped_member);
  return &member[index];
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__orientation(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const float * item =
    ((const float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__orientation(untyped_member, index));
  float * value =
    (float *)(untyped_value);
  *value = *item;
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__orientation(
  void * untyped_member, size_t index, const void * untyped_value)
{
  float * item =
    ((float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__orientation(untyped_member, index));
  const float * value =
    (const float *)(untyped_value);
  *item = *value;
}

size_t quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__angular_velocity(
  const void * untyped_member)
{
  (void)untyped_member;
  return 3;
}

const void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__angular_velocity(
  const void * untyped_member, size_t index)
{
  const float * member =
    (const float *)(untyped_member);
  return &member[index];
}

void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__angular_velocity(
  void * untyped_member, size_t index)
{
  float * member =
    (float *)(untyped_member);
  return &member[index];
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__angular_velocity(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const float * item =
    ((const float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__angular_velocity(untyped_member, index));
  float * value =
    (float *)(untyped_value);
  *value = *item;
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__angular_velocity(
  void * untyped_member, size_t index, const void * untyped_value)
{
  float * item =
    ((float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__angular_velocity(untyped_member, index));
  const float * value =
    (const float *)(untyped_value);
  *item = *value;
}

size_t quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__lidar_distances(
  const void * untyped_member)
{
  (void)untyped_member;
  return 4;
}

const void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__lidar_distances(
  const void * untyped_member, size_t index)
{
  const float * member =
    (const float *)(untyped_member);
  return &member[index];
}

void * quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__lidar_distances(
  void * untyped_member, size_t index)
{
  float * member =
    (float *)(untyped_member);
  return &member[index];
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__lidar_distances(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const float * item =
    ((const float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__lidar_distances(untyped_member, index));
  float * value =
    (float *)(untyped_value);
  *value = *item;
}

void quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__lidar_distances(
  void * untyped_member, size_t index, const void * untyped_value)
{
  float * item =
    ((float *)
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__lidar_distances(untyped_member, index));
  const float * value =
    (const float *)(untyped_value);
  *item = *value;
}

static rosidl_typesupport_introspection_c__MessageMember quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_message_member_array[5] = {
  {
    "relative_goal",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    3,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs__msg__State, relative_goal),  // bytes offset in struct
    NULL,  // default value
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__relative_goal,  // size() function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__relative_goal,  // get_const(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__relative_goal,  // get(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__relative_goal,  // fetch(index, &value) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__relative_goal,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "velocity",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    3,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs__msg__State, velocity),  // bytes offset in struct
    NULL,  // default value
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__velocity,  // size() function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__velocity,  // get_const(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__velocity,  // get(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__velocity,  // fetch(index, &value) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__velocity,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "orientation",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    4,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs__msg__State, orientation),  // bytes offset in struct
    NULL,  // default value
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__orientation,  // size() function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__orientation,  // get_const(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__orientation,  // get(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__orientation,  // fetch(index, &value) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__orientation,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "angular_velocity",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    3,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs__msg__State, angular_velocity),  // bytes offset in struct
    NULL,  // default value
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__angular_velocity,  // size() function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__angular_velocity,  // get_const(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__angular_velocity,  // get(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__angular_velocity,  // fetch(index, &value) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__angular_velocity,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "lidar_distances",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    true,  // is array
    4,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs__msg__State, lidar_distances),  // bytes offset in struct
    NULL,  // default value
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__size_function__State__lidar_distances,  // size() function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_const_function__State__lidar_distances,  // get_const(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__get_function__State__lidar_distances,  // get(index) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__fetch_function__State__lidar_distances,  // fetch(index, &value) function pointer
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__assign_function__State__lidar_distances,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_message_members = {
  "quadrotor_rl_msgs__msg",  // message namespace
  "State",  // message name
  5,  // number of fields
  sizeof(quadrotor_rl_msgs__msg__State),
  false,  // has_any_key_member_
  quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_message_member_array,  // message members
  quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_init_function,  // function to initialize message memory (memory has to be allocated)
  quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_message_type_support_handle = {
  0,
  &quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_message_members,
  get_message_typesupport_handle_function,
  &quadrotor_rl_msgs__msg__State__get_type_hash,
  &quadrotor_rl_msgs__msg__State__get_type_description,
  &quadrotor_rl_msgs__msg__State__get_type_description_sources,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_quadrotor_rl_msgs
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, quadrotor_rl_msgs, msg, State)() {
  if (!quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_message_type_support_handle.typesupport_identifier) {
    quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &quadrotor_rl_msgs__msg__State__rosidl_typesupport_introspection_c__State_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
