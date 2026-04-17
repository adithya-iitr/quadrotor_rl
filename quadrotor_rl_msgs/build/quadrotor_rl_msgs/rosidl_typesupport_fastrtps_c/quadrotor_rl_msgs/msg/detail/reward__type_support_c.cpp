// generated from rosidl_typesupport_fastrtps_c/resource/idl__type_support_c.cpp.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice
#include "quadrotor_rl_msgs/msg/detail/reward__rosidl_typesupport_fastrtps_c.h"


#include <cassert>
#include <cstddef>
#include <limits>
#include <string>
#include "rosidl_typesupport_fastrtps_c/identifier.h"
#include "rosidl_typesupport_fastrtps_c/serialization_helpers.hpp"
#include "rosidl_typesupport_fastrtps_c/wstring_conversion.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "quadrotor_rl_msgs/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "quadrotor_rl_msgs/msg/detail/reward__struct.h"
#include "quadrotor_rl_msgs/msg/detail/reward__functions.h"
#include "fastcdr/Cdr.h"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif

#include "rosidl_runtime_c/string.h"  // termination_reason
#include "rosidl_runtime_c/string_functions.h"  // termination_reason

// forward declare type support functions


using _Reward__ros_msg_type = quadrotor_rl_msgs__msg__Reward;


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
bool cdr_serialize_quadrotor_rl_msgs__msg__Reward(
  const quadrotor_rl_msgs__msg__Reward * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: value
  {
    cdr << ros_message->value;
  }

  // Field name: episode_done
  {
    cdr << (ros_message->episode_done ? true : false);
  }

  // Field name: termination_reason
  {
    const rosidl_runtime_c__String * str = &ros_message->termination_reason;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
bool cdr_deserialize_quadrotor_rl_msgs__msg__Reward(
  eprosima::fastcdr::Cdr & cdr,
  quadrotor_rl_msgs__msg__Reward * ros_message)
{
  // Field name: value
  {
    cdr >> ros_message->value;
  }

  // Field name: episode_done
  {
    uint8_t tmp;
    cdr >> tmp;
    ros_message->episode_done = tmp ? true : false;
  }

  // Field name: termination_reason
  {
    std::string tmp;
    cdr >> tmp;
    if (!ros_message->termination_reason.data) {
      rosidl_runtime_c__String__init(&ros_message->termination_reason);
    }
    bool succeeded = rosidl_runtime_c__String__assign(
      &ros_message->termination_reason,
      tmp.c_str());
    if (!succeeded) {
      fprintf(stderr, "failed to assign string into field 'termination_reason'\n");
      return false;
    }
  }

  return true;
}  // NOLINT(readability/fn_size)


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
size_t get_serialized_size_quadrotor_rl_msgs__msg__Reward(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _Reward__ros_msg_type * ros_message = static_cast<const _Reward__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: value
  {
    size_t item_size = sizeof(ros_message->value);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: episode_done
  {
    size_t item_size = sizeof(ros_message->episode_done);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: termination_reason
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->termination_reason.size + 1);

  return current_alignment - initial_alignment;
}


ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
size_t max_serialized_size_quadrotor_rl_msgs__msg__Reward(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // Field name: value
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Field name: episode_done
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: termination_reason
  {
    size_t array_size = 1;
    full_bounded = false;
    is_plain = false;
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += padding +
        eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
        1;
    }
  }


  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = quadrotor_rl_msgs__msg__Reward;
    is_plain =
      (
      offsetof(DataType, termination_reason) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
bool cdr_serialize_key_quadrotor_rl_msgs__msg__Reward(
  const quadrotor_rl_msgs__msg__Reward * ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  // Field name: value
  {
    cdr << ros_message->value;
  }

  // Field name: episode_done
  {
    cdr << (ros_message->episode_done ? true : false);
  }

  // Field name: termination_reason
  {
    const rosidl_runtime_c__String * str = &ros_message->termination_reason;
    if (str->capacity == 0 || str->capacity <= str->size) {
      fprintf(stderr, "string capacity not greater than size\n");
      return false;
    }
    if (str->data[str->size] != '\0') {
      fprintf(stderr, "string not null-terminated\n");
      return false;
    }
    cdr << str->data;
  }

  return true;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
size_t get_serialized_size_key_quadrotor_rl_msgs__msg__Reward(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _Reward__ros_msg_type * ros_message = static_cast<const _Reward__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;

  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // Field name: value
  {
    size_t item_size = sizeof(ros_message->value);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: episode_done
  {
    size_t item_size = sizeof(ros_message->episode_done);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  // Field name: termination_reason
  current_alignment += padding +
    eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
    (ros_message->termination_reason.size + 1);

  return current_alignment - initial_alignment;
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_quadrotor_rl_msgs
size_t max_serialized_size_key_quadrotor_rl_msgs__msg__Reward(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;
  // Field name: value
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint32_t);
    current_alignment += array_size * sizeof(uint32_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint32_t));
  }

  // Field name: episode_done
  {
    size_t array_size = 1;
    last_member_size = array_size * sizeof(uint8_t);
    current_alignment += array_size * sizeof(uint8_t);
  }

  // Field name: termination_reason
  {
    size_t array_size = 1;
    full_bounded = false;
    is_plain = false;
    for (size_t index = 0; index < array_size; ++index) {
      current_alignment += padding +
        eprosima::fastcdr::Cdr::alignment(current_alignment, padding) +
        1;
    }
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = quadrotor_rl_msgs__msg__Reward;
    is_plain =
      (
      offsetof(DataType, termination_reason) +
      last_member_size
      ) == ret_val;
  }
  return ret_val;
}


static bool _Reward__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const quadrotor_rl_msgs__msg__Reward * ros_message = static_cast<const quadrotor_rl_msgs__msg__Reward *>(untyped_ros_message);
  (void)ros_message;
  return cdr_serialize_quadrotor_rl_msgs__msg__Reward(ros_message, cdr);
}

static bool _Reward__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  quadrotor_rl_msgs__msg__Reward * ros_message = static_cast<quadrotor_rl_msgs__msg__Reward *>(untyped_ros_message);
  (void)ros_message;
  return cdr_deserialize_quadrotor_rl_msgs__msg__Reward(cdr, ros_message);
}

static uint32_t _Reward__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_quadrotor_rl_msgs__msg__Reward(
      untyped_ros_message, 0));
}

static size_t _Reward__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_quadrotor_rl_msgs__msg__Reward(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}


static message_type_support_callbacks_t __callbacks_Reward = {
  "quadrotor_rl_msgs::msg",
  "Reward",
  _Reward__cdr_serialize,
  _Reward__cdr_deserialize,
  _Reward__get_serialized_size,
  _Reward__max_serialized_size,
  nullptr
};

static rosidl_message_type_support_t _Reward__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_Reward,
  get_message_typesupport_handle_function,
  &quadrotor_rl_msgs__msg__Reward__get_type_hash,
  &quadrotor_rl_msgs__msg__Reward__get_type_description,
  &quadrotor_rl_msgs__msg__Reward__get_type_description_sources,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, quadrotor_rl_msgs, msg, Reward)() {
  return &_Reward__type_support;
}

#if defined(__cplusplus)
}
#endif
