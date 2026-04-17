// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/reward.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__TRAITS_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "quadrotor_rl_msgs/msg/detail/reward__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace quadrotor_rl_msgs
{

namespace msg
{

inline void to_flow_style_yaml(
  const Reward & msg,
  std::ostream & out)
{
  out << "{";
  // member: value
  {
    out << "value: ";
    rosidl_generator_traits::value_to_yaml(msg.value, out);
    out << ", ";
  }

  // member: episode_done
  {
    out << "episode_done: ";
    rosidl_generator_traits::value_to_yaml(msg.episode_done, out);
    out << ", ";
  }

  // member: termination_reason
  {
    out << "termination_reason: ";
    rosidl_generator_traits::value_to_yaml(msg.termination_reason, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Reward & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: value
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "value: ";
    rosidl_generator_traits::value_to_yaml(msg.value, out);
    out << "\n";
  }

  // member: episode_done
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "episode_done: ";
    rosidl_generator_traits::value_to_yaml(msg.episode_done, out);
    out << "\n";
  }

  // member: termination_reason
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "termination_reason: ";
    rosidl_generator_traits::value_to_yaml(msg.termination_reason, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Reward & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace quadrotor_rl_msgs

namespace rosidl_generator_traits
{

[[deprecated("use quadrotor_rl_msgs::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const quadrotor_rl_msgs::msg::Reward & msg,
  std::ostream & out, size_t indentation = 0)
{
  quadrotor_rl_msgs::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use quadrotor_rl_msgs::msg::to_yaml() instead")]]
inline std::string to_yaml(const quadrotor_rl_msgs::msg::Reward & msg)
{
  return quadrotor_rl_msgs::msg::to_yaml(msg);
}

template<>
inline const char * data_type<quadrotor_rl_msgs::msg::Reward>()
{
  return "quadrotor_rl_msgs::msg::Reward";
}

template<>
inline const char * name<quadrotor_rl_msgs::msg::Reward>()
{
  return "quadrotor_rl_msgs/msg/Reward";
}

template<>
struct has_fixed_size<quadrotor_rl_msgs::msg::Reward>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<quadrotor_rl_msgs::msg::Reward>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<quadrotor_rl_msgs::msg::Reward>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__TRAITS_HPP_
