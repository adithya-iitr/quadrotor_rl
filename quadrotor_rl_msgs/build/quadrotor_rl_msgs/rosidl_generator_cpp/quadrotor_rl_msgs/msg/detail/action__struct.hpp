// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from quadrotor_rl_msgs:msg/Action.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/action.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__STRUCT_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__quadrotor_rl_msgs__msg__Action __attribute__((deprecated))
#else
# define DEPRECATED__quadrotor_rl_msgs__msg__Action __declspec(deprecated)
#endif

namespace quadrotor_rl_msgs
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct Action_
{
  using Type = Action_<ContainerAllocator>;

  explicit Action_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->use_attitude_mode = false;
      this->roll_cmd = 0.0f;
      this->pitch_cmd = 0.0f;
      this->yaw_rate_cmd = 0.0f;
      this->thrust_cmd = 0.0f;
      this->thrust_0 = 0.0f;
      this->thrust_1 = 0.0f;
      this->thrust_2 = 0.0f;
      this->thrust_3 = 0.0f;
    }
  }

  explicit Action_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->use_attitude_mode = false;
      this->roll_cmd = 0.0f;
      this->pitch_cmd = 0.0f;
      this->yaw_rate_cmd = 0.0f;
      this->thrust_cmd = 0.0f;
      this->thrust_0 = 0.0f;
      this->thrust_1 = 0.0f;
      this->thrust_2 = 0.0f;
      this->thrust_3 = 0.0f;
    }
  }

  // field types and members
  using _use_attitude_mode_type =
    bool;
  _use_attitude_mode_type use_attitude_mode;
  using _roll_cmd_type =
    float;
  _roll_cmd_type roll_cmd;
  using _pitch_cmd_type =
    float;
  _pitch_cmd_type pitch_cmd;
  using _yaw_rate_cmd_type =
    float;
  _yaw_rate_cmd_type yaw_rate_cmd;
  using _thrust_cmd_type =
    float;
  _thrust_cmd_type thrust_cmd;
  using _thrust_0_type =
    float;
  _thrust_0_type thrust_0;
  using _thrust_1_type =
    float;
  _thrust_1_type thrust_1;
  using _thrust_2_type =
    float;
  _thrust_2_type thrust_2;
  using _thrust_3_type =
    float;
  _thrust_3_type thrust_3;

  // setters for named parameter idiom
  Type & set__use_attitude_mode(
    const bool & _arg)
  {
    this->use_attitude_mode = _arg;
    return *this;
  }
  Type & set__roll_cmd(
    const float & _arg)
  {
    this->roll_cmd = _arg;
    return *this;
  }
  Type & set__pitch_cmd(
    const float & _arg)
  {
    this->pitch_cmd = _arg;
    return *this;
  }
  Type & set__yaw_rate_cmd(
    const float & _arg)
  {
    this->yaw_rate_cmd = _arg;
    return *this;
  }
  Type & set__thrust_cmd(
    const float & _arg)
  {
    this->thrust_cmd = _arg;
    return *this;
  }
  Type & set__thrust_0(
    const float & _arg)
  {
    this->thrust_0 = _arg;
    return *this;
  }
  Type & set__thrust_1(
    const float & _arg)
  {
    this->thrust_1 = _arg;
    return *this;
  }
  Type & set__thrust_2(
    const float & _arg)
  {
    this->thrust_2 = _arg;
    return *this;
  }
  Type & set__thrust_3(
    const float & _arg)
  {
    this->thrust_3 = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    quadrotor_rl_msgs::msg::Action_<ContainerAllocator> *;
  using ConstRawPtr =
    const quadrotor_rl_msgs::msg::Action_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<quadrotor_rl_msgs::msg::Action_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<quadrotor_rl_msgs::msg::Action_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      quadrotor_rl_msgs::msg::Action_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<quadrotor_rl_msgs::msg::Action_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      quadrotor_rl_msgs::msg::Action_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<quadrotor_rl_msgs::msg::Action_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<quadrotor_rl_msgs::msg::Action_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<quadrotor_rl_msgs::msg::Action_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__quadrotor_rl_msgs__msg__Action
    std::shared_ptr<quadrotor_rl_msgs::msg::Action_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__quadrotor_rl_msgs__msg__Action
    std::shared_ptr<quadrotor_rl_msgs::msg::Action_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const Action_ & other) const
  {
    if (this->use_attitude_mode != other.use_attitude_mode) {
      return false;
    }
    if (this->roll_cmd != other.roll_cmd) {
      return false;
    }
    if (this->pitch_cmd != other.pitch_cmd) {
      return false;
    }
    if (this->yaw_rate_cmd != other.yaw_rate_cmd) {
      return false;
    }
    if (this->thrust_cmd != other.thrust_cmd) {
      return false;
    }
    if (this->thrust_0 != other.thrust_0) {
      return false;
    }
    if (this->thrust_1 != other.thrust_1) {
      return false;
    }
    if (this->thrust_2 != other.thrust_2) {
      return false;
    }
    if (this->thrust_3 != other.thrust_3) {
      return false;
    }
    return true;
  }
  bool operator!=(const Action_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct Action_

// alias to use template instance with default allocator
using Action =
  quadrotor_rl_msgs::msg::Action_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace quadrotor_rl_msgs

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__ACTION__STRUCT_HPP_
