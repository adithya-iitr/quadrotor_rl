// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "quadrotor_rl_msgs/msg/detail/reward__rosidl_typesupport_introspection_c.h"
#include "quadrotor_rl_msgs/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "quadrotor_rl_msgs/msg/detail/reward__functions.h"
#include "quadrotor_rl_msgs/msg/detail/reward__struct.h"


// Include directives for member types
// Member `termination_reason`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  quadrotor_rl_msgs__msg__Reward__init(message_memory);
}

void quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_fini_function(void * message_memory)
{
  quadrotor_rl_msgs__msg__Reward__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_message_member_array[3] = {
  {
    "value",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs__msg__Reward, value),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "episode_done",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs__msg__Reward, episode_done),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "termination_reason",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs__msg__Reward, termination_reason),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_message_members = {
  "quadrotor_rl_msgs__msg",  // message namespace
  "Reward",  // message name
  3,  // number of fields
  sizeof(quadrotor_rl_msgs__msg__Reward),
  false,  // has_any_key_member_
  quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_message_member_array,  // message members
  quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_init_function,  // function to initialize message memory (memory has to be allocated)
  quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_message_type_support_handle = {
  0,
  &quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_message_members,
  get_message_typesupport_handle_function,
  &quadrotor_rl_msgs__msg__Reward__get_type_hash,
  &quadrotor_rl_msgs__msg__Reward__get_type_description,
  &quadrotor_rl_msgs__msg__Reward__get_type_description_sources,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_quadrotor_rl_msgs
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, quadrotor_rl_msgs, msg, Reward)() {
  if (!quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_message_type_support_handle.typesupport_identifier) {
    quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &quadrotor_rl_msgs__msg__Reward__rosidl_typesupport_introspection_c__Reward_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
