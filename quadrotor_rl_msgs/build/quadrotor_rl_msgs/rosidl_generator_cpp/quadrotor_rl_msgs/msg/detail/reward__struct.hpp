// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/reward.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__STRUCT_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__quadrotor_rl_msgs__msg__Reward __attribute__((deprecated))
#else
# define DEPRECATED__quadrotor_rl_msgs__msg__Reward __declspec(deprecated)
#endif

namespace quadrotor_rl_msgs
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct Reward_
{
  using Type = Reward_<ContainerAllocator>;

  explicit Reward_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->value = 0.0f;
      this->episode_done = false;
      this->termination_reason = "";
    }
  }

  explicit Reward_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : termination_reason(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->value = 0.0f;
      this->episode_done = false;
      this->termination_reason = "";
    }
  }

  // field types and members
  using _value_type =
    float;
  _value_type value;
  using _episode_done_type =
    bool;
  _episode_done_type episode_done;
  using _termination_reason_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _termination_reason_type termination_reason;

  // setters for named parameter idiom
  Type & set__value(
    const float & _arg)
  {
    this->value = _arg;
    return *this;
  }
  Type & set__episode_done(
    const bool & _arg)
  {
    this->episode_done = _arg;
    return *this;
  }
  Type & set__termination_reason(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->termination_reason = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    quadrotor_rl_msgs::msg::Reward_<ContainerAllocator> *;
  using ConstRawPtr =
    const quadrotor_rl_msgs::msg::Reward_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<quadrotor_rl_msgs::msg::Reward_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<quadrotor_rl_msgs::msg::Reward_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      quadrotor_rl_msgs::msg::Reward_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<quadrotor_rl_msgs::msg::Reward_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      quadrotor_rl_msgs::msg::Reward_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<quadrotor_rl_msgs::msg::Reward_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<quadrotor_rl_msgs::msg::Reward_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<quadrotor_rl_msgs::msg::Reward_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__quadrotor_rl_msgs__msg__Reward
    std::shared_ptr<quadrotor_rl_msgs::msg::Reward_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__quadrotor_rl_msgs__msg__Reward
    std::shared_ptr<quadrotor_rl_msgs::msg::Reward_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const Reward_ & other) const
  {
    if (this->value != other.value) {
      return false;
    }
    if (this->episode_done != other.episode_done) {
      return false;
    }
    if (this->termination_reason != other.termination_reason) {
      return false;
    }
    return true;
  }
  bool operator!=(const Reward_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct Reward_

// alias to use template instance with default allocator
using Reward =
  quadrotor_rl_msgs::msg::Reward_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace quadrotor_rl_msgs

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__REWARD__STRUCT_HPP_
