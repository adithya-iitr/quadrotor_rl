// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from quadrotor_rl_msgs:msg/State.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "quadrotor_rl_msgs/msg/state.hpp"


#ifndef QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__STRUCT_HPP_
#define QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <cstdint>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__quadrotor_rl_msgs__msg__State __attribute__((deprecated))
#else
# define DEPRECATED__quadrotor_rl_msgs__msg__State __declspec(deprecated)
#endif

namespace quadrotor_rl_msgs
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct State_
{
  using Type = State_<ContainerAllocator>;

  explicit State_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      std::fill<typename std::array<float, 3>::iterator, float>(this->relative_goal.begin(), this->relative_goal.end(), 0.0f);
      std::fill<typename std::array<float, 3>::iterator, float>(this->velocity.begin(), this->velocity.end(), 0.0f);
      std::fill<typename std::array<float, 4>::iterator, float>(this->orientation.begin(), this->orientation.end(), 0.0f);
      std::fill<typename std::array<float, 3>::iterator, float>(this->angular_velocity.begin(), this->angular_velocity.end(), 0.0f);
      std::fill<typename std::array<float, 4>::iterator, float>(this->lidar_distances.begin(), this->lidar_distances.end(), 0.0f);
    }
  }

  explicit State_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : relative_goal(_alloc),
    velocity(_alloc),
    orientation(_alloc),
    angular_velocity(_alloc),
    lidar_distances(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      std::fill<typename std::array<float, 3>::iterator, float>(this->relative_goal.begin(), this->relative_goal.end(), 0.0f);
      std::fill<typename std::array<float, 3>::iterator, float>(this->velocity.begin(), this->velocity.end(), 0.0f);
      std::fill<typename std::array<float, 4>::iterator, float>(this->orientation.begin(), this->orientation.end(), 0.0f);
      std::fill<typename std::array<float, 3>::iterator, float>(this->angular_velocity.begin(), this->angular_velocity.end(), 0.0f);
      std::fill<typename std::array<float, 4>::iterator, float>(this->lidar_distances.begin(), this->lidar_distances.end(), 0.0f);
    }
  }

  // field types and members
  using _relative_goal_type =
    std::array<float, 3>;
  _relative_goal_type relative_goal;
  using _velocity_type =
    std::array<float, 3>;
  _velocity_type velocity;
  using _orientation_type =
    std::array<float, 4>;
  _orientation_type orientation;
  using _angular_velocity_type =
    std::array<float, 3>;
  _angular_velocity_type angular_velocity;
  using _lidar_distances_type =
    std::array<float, 4>;
  _lidar_distances_type lidar_distances;

  // setters for named parameter idiom
  Type & set__relative_goal(
    const std::array<float, 3> & _arg)
  {
    this->relative_goal = _arg;
    return *this;
  }
  Type & set__velocity(
    const std::array<float, 3> & _arg)
  {
    this->velocity = _arg;
    return *this;
  }
  Type & set__orientation(
    const std::array<float, 4> & _arg)
  {
    this->orientation = _arg;
    return *this;
  }
  Type & set__angular_velocity(
    const std::array<float, 3> & _arg)
  {
    this->angular_velocity = _arg;
    return *this;
  }
  Type & set__lidar_distances(
    const std::array<float, 4> & _arg)
  {
    this->lidar_distances = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    quadrotor_rl_msgs::msg::State_<ContainerAllocator> *;
  using ConstRawPtr =
    const quadrotor_rl_msgs::msg::State_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<quadrotor_rl_msgs::msg::State_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<quadrotor_rl_msgs::msg::State_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      quadrotor_rl_msgs::msg::State_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<quadrotor_rl_msgs::msg::State_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      quadrotor_rl_msgs::msg::State_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<quadrotor_rl_msgs::msg::State_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<quadrotor_rl_msgs::msg::State_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<quadrotor_rl_msgs::msg::State_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__quadrotor_rl_msgs__msg__State
    std::shared_ptr<quadrotor_rl_msgs::msg::State_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__quadrotor_rl_msgs__msg__State
    std::shared_ptr<quadrotor_rl_msgs::msg::State_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const State_ & other) const
  {
    if (this->relative_goal != other.relative_goal) {
      return false;
    }
    if (this->velocity != other.velocity) {
      return false;
    }
    if (this->orientation != other.orientation) {
      return false;
    }
    if (this->angular_velocity != other.angular_velocity) {
      return false;
    }
    if (this->lidar_distances != other.lidar_distances) {
      return false;
    }
    return true;
  }
  bool operator!=(const State_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct State_

// alias to use template instance with default allocator
using State =
  quadrotor_rl_msgs::msg::State_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace quadrotor_rl_msgs

#endif  // QUADROTOR_RL_MSGS__MSG__DETAIL__STATE__STRUCT_HPP_
