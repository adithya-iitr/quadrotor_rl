// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from quadrotor_rl_msgs:msg/Action.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/action.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__BUILDER_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "quadrotor_rl_msgs/msg/detail/action__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace quadrotor_rl_msgs
{

namespace msg
{

namespace builder
{

class Init_Action_thrust_3
{
public:
  explicit Init_Action_thrust_3(::quadrotor_rl_msgs::msg::Action & msg)
  : msg_(msg)
  {}
  ::quadrotor_rl_msgs::msg::Action thrust_3(::quadrotor_rl_msgs::msg::Action::_thrust_3_type arg)
  {
    msg_.thrust_3 = std::move(arg);
    return std::move(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

class Init_Action_thrust_2
{
public:
  explicit Init_Action_thrust_2(::quadrotor_rl_msgs::msg::Action & msg)
  : msg_(msg)
  {}
  Init_Action_thrust_3 thrust_2(::quadrotor_rl_msgs::msg::Action::_thrust_2_type arg)
  {
    msg_.thrust_2 = std::move(arg);
    return Init_Action_thrust_3(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

class Init_Action_thrust_1
{
public:
  explicit Init_Action_thrust_1(::quadrotor_rl_msgs::msg::Action & msg)
  : msg_(msg)
  {}
  Init_Action_thrust_2 thrust_1(::quadrotor_rl_msgs::msg::Action::_thrust_1_type arg)
  {
    msg_.thrust_1 = std::move(arg);
    return Init_Action_thrust_2(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

class Init_Action_thrust_0
{
public:
  explicit Init_Action_thrust_0(::quadrotor_rl_msgs::msg::Action & msg)
  : msg_(msg)
  {}
  Init_Action_thrust_1 thrust_0(::quadrotor_rl_msgs::msg::Action::_thrust_0_type arg)
  {
    msg_.thrust_0 = std::move(arg);
    return Init_Action_thrust_1(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

class Init_Action_thrust_cmd
{
public:
  explicit Init_Action_thrust_cmd(::quadrotor_rl_msgs::msg::Action & msg)
  : msg_(msg)
  {}
  Init_Action_thrust_0 thrust_cmd(::quadrotor_rl_msgs::msg::Action::_thrust_cmd_type arg)
  {
    msg_.thrust_cmd = std::move(arg);
    return Init_Action_thrust_0(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

class Init_Action_yaw_rate_cmd
{
public:
  explicit Init_Action_yaw_rate_cmd(::quadrotor_rl_msgs::msg::Action & msg)
  : msg_(msg)
  {}
  Init_Action_thrust_cmd yaw_rate_cmd(::quadrotor_rl_msgs::msg::Action::_yaw_rate_cmd_type arg)
  {
    msg_.yaw_rate_cmd = std::move(arg);
    return Init_Action_thrust_cmd(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

class Init_Action_pitch_cmd
{
public:
  explicit Init_Action_pitch_cmd(::quadrotor_rl_msgs::msg::Action & msg)
  : msg_(msg)
  {}
  Init_Action_yaw_rate_cmd pitch_cmd(::quadrotor_rl_msgs::msg::Action::_pitch_cmd_type arg)
  {
    msg_.pitch_cmd = std::move(arg);
    return Init_Action_yaw_rate_cmd(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

class Init_Action_roll_cmd
{
public:
  explicit Init_Action_roll_cmd(::quadrotor_rl_msgs::msg::Action & msg)
  : msg_(msg)
  {}
  Init_Action_pitch_cmd roll_cmd(::quadrotor_rl_msgs::msg::Action::_roll_cmd_type arg)
  {
    msg_.roll_cmd = std::move(arg);
    return Init_Action_pitch_cmd(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

class Init_Action_use_attitude_mode
{
public:
  Init_Action_use_attitude_mode()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Action_roll_cmd use_attitude_mode(::quadrotor_rl_msgs::msg::Action::_use_attitude_mode_type arg)
  {
    msg_.use_attitude_mode = std::move(arg);
    return Init_Action_roll_cmd(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Action msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::quadrotor_rl_msgs::msg::Action>()
{
  return quadrotor_rl_msgs::msg::builder::Init_Action_use_attitude_mode();
}

}  // namespace quadrotor_rl_msgs

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__BUILDER_HPP_
