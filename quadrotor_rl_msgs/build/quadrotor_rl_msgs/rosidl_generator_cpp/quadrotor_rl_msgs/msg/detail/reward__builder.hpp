// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/reward.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__BUILDER_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "quadrotor_rl_msgs/msg/detail/reward__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace quadrotor_rl_msgs
{

namespace msg
{

namespace builder
{

class Init_Reward_termination_reason
{
public:
  explicit Init_Reward_termination_reason(::quadrotor_rl_msgs::msg::Reward & msg)
  : msg_(msg)
  {}
  ::quadrotor_rl_msgs::msg::Reward termination_reason(::quadrotor_rl_msgs::msg::Reward::_termination_reason_type arg)
  {
    msg_.termination_reason = std::move(arg);
    return std::move(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Reward msg_;
};

class Init_Reward_episode_done
{
public:
  explicit Init_Reward_episode_done(::quadrotor_rl_msgs::msg::Reward & msg)
  : msg_(msg)
  {}
  Init_Reward_termination_reason episode_done(::quadrotor_rl_msgs::msg::Reward::_episode_done_type arg)
  {
    msg_.episode_done = std::move(arg);
    return Init_Reward_termination_reason(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Reward msg_;
};

class Init_Reward_value
{
public:
  Init_Reward_value()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Reward_episode_done value(::quadrotor_rl_msgs::msg::Reward::_value_type arg)
  {
    msg_.value = std::move(arg);
    return Init_Reward_episode_done(msg_);
  }

private:
  ::quadrotor_rl_msgs::msg::Reward msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::quadrotor_rl_msgs::msg::Reward>()
{
  return quadrotor_rl_msgs::msg::builder::Init_Reward_value();
}

}  // namespace quadrotor_rl_msgs

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__BUILDER_HPP_
