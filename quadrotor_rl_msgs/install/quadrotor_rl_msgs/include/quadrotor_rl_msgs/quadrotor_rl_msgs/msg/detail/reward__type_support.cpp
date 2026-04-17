// generated from rosidl_typesupport_introspection_cpp/resource/idl__type_support.cpp.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice

#include "array"
#include "cstddef"
#include "string"
#include "vector"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_interface/macros.h"
#include "quadrotor_rl_msgs/msg/detail/reward__functions.h"
#include "quadrotor_rl_msgs/msg/detail/reward__struct.hpp"
#include "rosidl_typesupport_introspection_cpp/field_types.hpp"
#include "rosidl_typesupport_introspection_cpp/identifier.hpp"
#include "rosidl_typesupport_introspection_cpp/message_introspection.hpp"
#include "rosidl_typesupport_introspection_cpp/message_type_support_decl.hpp"
#include "rosidl_typesupport_introspection_cpp/visibility_control.h"

namespace quadrotor_rl_msgs
{

namespace msg
{

namespace rosidl_typesupport_introspection_cpp
{

void Reward_init_function(
  void * message_memory, rosidl_runtime_cpp::MessageInitialization _init)
{
  new (message_memory) quadrotor_rl_msgs::msg::Reward(_init);
}

void Reward_fini_function(void * message_memory)
{
  auto typed_message = static_cast<quadrotor_rl_msgs::msg::Reward *>(message_memory);
  typed_message->~Reward();
}

static const ::rosidl_typesupport_introspection_cpp::MessageMember Reward_message_member_array[3] = {
  {
    "value",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_FLOAT,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs::msg::Reward, value),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "episode_done",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_BOOLEAN,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs::msg::Reward, episode_done),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  },
  {
    "termination_reason",  // name
    ::rosidl_typesupport_introspection_cpp::ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    nullptr,  // members of sub message
    false,  // is key
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(quadrotor_rl_msgs::msg::Reward, termination_reason),  // bytes offset in struct
    nullptr,  // default value
    nullptr,  // size() function pointer
    nullptr,  // get_const(index) function pointer
    nullptr,  // get(index) function pointer
    nullptr,  // fetch(index, &value) function pointer
    nullptr,  // assign(index, value) function pointer
    nullptr  // resize(index) function pointer
  }
};

static const ::rosidl_typesupport_introspection_cpp::MessageMembers Reward_message_members = {
  "quadrotor_rl_msgs::msg",  // message namespace
  "Reward",  // message name
  3,  // number of fields
  sizeof(quadrotor_rl_msgs::msg::Reward),
  false,  // has_any_key_member_
  Reward_message_member_array,  // message members
  Reward_init_function,  // function to initialize message memory (memory has to be allocated)
  Reward_fini_function  // function to terminate message instance (will not free memory)
};

static const rosidl_message_type_support_t Reward_message_type_support_handle = {
  ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  &Reward_message_members,
  get_message_typesupport_handle_function,
  &quadrotor_rl_msgs__msg__Reward__get_type_hash,
  &quadrotor_rl_msgs__msg__Reward__get_type_description,
  &quadrotor_rl_msgs__msg__Reward__get_type_description_sources,
};

}  // namespace rosidl_typesupport_introspection_cpp

}  // namespace msg

}  // namespace quadrotor_rl_msgs


namespace rosidl_typesupport_introspection_cpp
{

template<>
ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<quadrotor_rl_msgs::msg::Reward>()
{
  return &::quadrotor_rl_msgs::msg::rosidl_typesupport_introspection_cpp::Reward_message_type_support_handle;
}

}  // namespace rosidl_typesupport_introspection_cpp

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_INTROSPECTION_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, quadrotor_rl_msgs, msg, Reward)() {
  return &::quadrotor_rl_msgs::msg::rosidl_typesupport_introspection_cpp::Reward_message_type_support_handle;
}

#ifdef __cplusplus
}
#endif
