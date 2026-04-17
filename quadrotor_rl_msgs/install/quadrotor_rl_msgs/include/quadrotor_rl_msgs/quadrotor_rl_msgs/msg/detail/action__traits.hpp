// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from quadrotor_rl_msgs:msg/Action.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/action.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__TRAITS_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "quadrotor_rl_msgs/msg/detail/action__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace quadrotor_rl_msgs
{

namespace msg
{

inline void to_flow_style_yaml(
  const Action & msg,
  std::ostream & out)
{
  out << "{";
  // member: use_attitude_mode
  {
    out << "use_attitude_mode: ";
    rosidl_generator_traits::value_to_yaml(msg.use_attitude_mode, out);
    out << ", ";
  }

  // member: roll_cmd
  {
    out << "roll_cmd: ";
    rosidl_generator_traits::value_to_yaml(msg.roll_cmd, out);
    out << ", ";
  }

  // member: pitch_cmd
  {
    out << "pitch_cmd: ";
    rosidl_generator_traits::value_to_yaml(msg.pitch_cmd, out);
    out << ", ";
  }

  // member: yaw_rate_cmd
  {
    out << "yaw_rate_cmd: ";
    rosidl_generator_traits::value_to_yaml(msg.yaw_rate_cmd, out);
    out << ", ";
  }

  // member: thrust_cmd
  {
    out << "thrust_cmd: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_cmd, out);
    out << ", ";
  }

  // member: thrust_0
  {
    out << "thrust_0: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_0, out);
    out << ", ";
  }

  // member: thrust_1
  {
    out << "thrust_1: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_1, out);
    out << ", ";
  }

  // member: thrust_2
  {
    out << "thrust_2: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_2, out);
    out << ", ";
  }

  // member: thrust_3
  {
    out << "thrust_3: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_3, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Action & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: use_attitude_mode
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "use_attitude_mode: ";
    rosidl_generator_traits::value_to_yaml(msg.use_attitude_mode, out);
    out << "\n";
  }

  // member: roll_cmd
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "roll_cmd: ";
    rosidl_generator_traits::value_to_yaml(msg.roll_cmd, out);
    out << "\n";
  }

  // member: pitch_cmd
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "pitch_cmd: ";
    rosidl_generator_traits::value_to_yaml(msg.pitch_cmd, out);
    out << "\n";
  }

  // member: yaw_rate_cmd
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "yaw_rate_cmd: ";
    rosidl_generator_traits::value_to_yaml(msg.yaw_rate_cmd, out);
    out << "\n";
  }

  // member: thrust_cmd
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "thrust_cmd: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_cmd, out);
    out << "\n";
  }

  // member: thrust_0
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "thrust_0: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_0, out);
    out << "\n";
  }

  // member: thrust_1
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "thrust_1: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_1, out);
    out << "\n";
  }

  // member: thrust_2
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "thrust_2: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_2, out);
    out << "\n";
  }

  // member: thrust_3
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "thrust_3: ";
    rosidl_generator_traits::value_to_yaml(msg.thrust_3, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Action & msg, bool use_flow_style = false)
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
  const quadrotor_rl_msgs::msg::Action & msg,
  std::ostream & out, size_t indentation = 0)
{
  quadrotor_rl_msgs::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use quadrotor_rl_msgs::msg::to_yaml() instead")]]
inline std::string to_yaml(const quadrotor_rl_msgs::msg::Action & msg)
{
  return quadrotor_rl_msgs::msg::to_yaml(msg);
}

template<>
inline const char * data_type<quadrotor_rl_msgs::msg::Action>()
{
  return "quadrotor_rl_msgs::msg::Action";
}

template<>
inline const char * name<quadrotor_rl_msgs::msg::Action>()
{
  return "quadrotor_rl_msgs/msg/Action";
}

template<>
struct has_fixed_size<quadrotor_rl_msgs::msg::Action>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<quadrotor_rl_msgs::msg::Action>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<quadrotor_rl_msgs::msg::Action>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__TRAITS_HPP_
