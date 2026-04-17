// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from quadrotor_rl_msgs:msg/State.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/state.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__TRAITS_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "quadrotor_rl_msgs/msg/detail/state__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace quadrotor_rl_msgs
{

namespace msg
{

inline void to_flow_style_yaml(
  const State & msg,
  std::ostream & out)
{
  out << "{";
  // member: relative_goal
  {
    if (msg.relative_goal.size() == 0) {
      out << "relative_goal: []";
    } else {
      out << "relative_goal: [";
      size_t pending_items = msg.relative_goal.size();
      for (auto item : msg.relative_goal) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: velocity
  {
    if (msg.velocity.size() == 0) {
      out << "velocity: []";
    } else {
      out << "velocity: [";
      size_t pending_items = msg.velocity.size();
      for (auto item : msg.velocity) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: orientation
  {
    if (msg.orientation.size() == 0) {
      out << "orientation: []";
    } else {
      out << "orientation: [";
      size_t pending_items = msg.orientation.size();
      for (auto item : msg.orientation) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: angular_velocity
  {
    if (msg.angular_velocity.size() == 0) {
      out << "angular_velocity: []";
    } else {
      out << "angular_velocity: [";
      size_t pending_items = msg.angular_velocity.size();
      for (auto item : msg.angular_velocity) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: lidar_distances
  {
    if (msg.lidar_distances.size() == 0) {
      out << "lidar_distances: []";
    } else {
      out << "lidar_distances: [";
      size_t pending_items = msg.lidar_distances.size();
      for (auto item : msg.lidar_distances) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const State & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: relative_goal
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.relative_goal.size() == 0) {
      out << "relative_goal: []\n";
    } else {
      out << "relative_goal:\n";
      for (auto item : msg.relative_goal) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: velocity
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.velocity.size() == 0) {
      out << "velocity: []\n";
    } else {
      out << "velocity:\n";
      for (auto item : msg.velocity) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: orientation
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.orientation.size() == 0) {
      out << "orientation: []\n";
    } else {
      out << "orientation:\n";
      for (auto item : msg.orientation) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: angular_velocity
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.angular_velocity.size() == 0) {
      out << "angular_velocity: []\n";
    } else {
      out << "angular_velocity:\n";
      for (auto item : msg.angular_velocity) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: lidar_distances
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.lidar_distances.size() == 0) {
      out << "lidar_distances: []\n";
    } else {
      out << "lidar_distances:\n";
      for (auto item : msg.lidar_distances) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const State & msg, bool use_flow_style = false)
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
  const quadrotor_rl_msgs::msg::State & msg,
  std::ostream & out, size_t indentation = 0)
{
  quadrotor_rl_msgs::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use quadrotor_rl_msgs::msg::to_yaml() instead")]]
inline std::string to_yaml(const quadrotor_rl_msgs::msg::State & msg)
{
  return quadrotor_rl_msgs::msg::to_yaml(msg);
}

template<>
inline const char * data_type<quadrotor_rl_msgs::msg::State>()
{
  return "quadrotor_rl_msgs::msg::State";
}

template<>
inline const char * name<quadrotor_rl_msgs::msg::State>()
{
  return "quadrotor_rl_msgs/msg/State";
}

template<>
struct has_fixed_size<quadrotor_rl_msgs::msg::State>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<quadrotor_rl_msgs::msg::State>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<quadrotor_rl_msgs::msg::State>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__TRAITS_HPP_
