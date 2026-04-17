// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from quadrotor_rl_msgs:msg/State.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/state.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__BUILDER_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "quadrotor_rl_msgs/msg/detail/state__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace quadrotor_rl_msgs
{

namespace msg
{

namespace builder
{

class Init_State_lidar_distances
{
public:
  explicit Init_State_lidar_distances(::quadrotor_rl_msgs::msg::State & msg)
  : msg_(msg)
  {}
  ::quadrotor_rl_msgs::msg::State lidar_distances(::quadrotor_rl_msgs::msg::State::_lidar_distances_type arg)
  {
    msg_.lidar_distances = std::move(arg);
    return std::move(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::State msg_;
};

class Init_State_angular_velocity
{
public:
  explicit Init_State_angular_velocity(::quadrotor_rl_msgs::msg::State & msg)
  : msg_(msg)
  {}
  Init_State_lidar_distances angular_velocity(::quadrotor_rl_msgs::msg::State::_angular_velocity_type arg)
  {
    msg_.angular_velocity = std::move(arg);
    return Init_State_lidar_distances(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::State msg_;
};

class Init_State_orientation
{
public:
  explicit Init_State_orientation(::quadrotor_rl_msgs::msg::State & msg)
  : msg_(msg)
  {}
  Init_State_angular_velocity orientation(::quadrotor_rl_msgs::msg::State::_orientation_type arg)
  {
    msg_.orientation = std::move(arg);
    return Init_State_angular_velocity(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::State msg_;
};

class Init_State_velocity
{
public:
  explicit Init_State_velocity(::quadrotor_rl_msgs::msg::State & msg)
  : msg_(msg)
  {}
  Init_State_orientation velocity(::quadrotor_rl_msgs::msg::State::_velocity_type arg)
  {
    msg_.velocity = std::move(arg);
    return Init_State_orientation(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::State msg_;
};

class Init_State_relative_goal
{
public:
  Init_State_relative_goal()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_State_velocity relative_goal(::quadrotor_rl_msgs::msg::State::_relative_goal_type arg)
  {
    msg_.relative_goal = std::move(arg);
    return Init_State_velocity(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::State msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::quadrotor_rl_msgs::msg::State>()
{
  return quadrotor_rl_msgs::msg::builder::Init_State_relative_goal();
}

}  // namespace quadrotor_rl_msgs

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__BUILDER_HPP_
