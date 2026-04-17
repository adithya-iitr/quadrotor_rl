// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from quadrotor_rl_msgs:msg/State.idl
// generated code does not contain a copyright notice

#include "quadrotor_rl_msgs/msg/detail/state__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_quadrotor_rl_msgs
const rosidl_type_hash_t *
quadrotor_rl_msgs__msg__State__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0xd1, 0x86, 0xed, 0xda, 0xf9, 0xf6, 0x76, 0x56,
      0x5e, 0x4a, 0x72, 0xbb, 0xf9, 0x90, 0x22, 0xed,
      0x4d, 0x53, 0x4e, 0x62, 0xdc, 0x5a, 0xe2, 0xf2,
      0x5f, 0xff, 0x15, 0x02, 0x6a, 0xbb, 0xd7, 0x0f,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types

// Hashes for external referenced types
#ifndef NDEBUG
#endif

static char quadrotor_rl_msgs__msg__State__TYPE_NAME[] = "quadrotor_rl_msgs/msg/State";

// Define type names, field names, and default values
static char quadrotor_rl_msgs__msg__State__FIELD_NAME__relative_goal[] = "relative_goal";
static char quadrotor_rl_msgs__msg__State__FIELD_NAME__velocity[] = "velocity";
static char quadrotor_rl_msgs__msg__State__FIELD_NAME__orientation[] = "orientation";
static char quadrotor_rl_msgs__msg__State__FIELD_NAME__angular_velocity[] = "angular_velocity";
static char quadrotor_rl_msgs__msg__State__FIELD_NAME__lidar_distances[] = "lidar_distances";

static rosidl_runtime_c__type_description__Field quadrotor_rl_msgs__msg__State__FIELDS[] = {
  {
    {quadrotor_rl_msgs__msg__State__FIELD_NAME__relative_goal, 13, 13},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT_ARRAY,
      3,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__State__FIELD_NAME__velocity, 8, 8},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT_ARRAY,
      3,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__State__FIELD_NAME__orientation, 11, 11},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT_ARRAY,
      4,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__State__FIELD_NAME__angular_velocity, 16, 16},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT_ARRAY,
      3,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__State__FIELD_NAME__lidar_distances, 15, 15},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT_ARRAY,
      4,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
quadrotor_rl_msgs__msg__State__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {quadrotor_rl_msgs__msg__State__TYPE_NAME, 27, 27},
      {quadrotor_rl_msgs__msg__State__FIELDS, 5, 5},
    },
    {NULL, 0, 0},
  };
  if (!constructed) {
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "float32[3] relative_goal\n"
  "float32[3] velocity\n"
  "float32[4] orientation\n"
  "float32[3] angular_velocity\n"
  "float32[4] lidar_distances";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
quadrotor_rl_msgs__msg__State__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {quadrotor_rl_msgs__msg__State__TYPE_NAME, 27, 27},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 123, 123},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
quadrotor_rl_msgs__msg__State__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[1];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 1, 1};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *quadrotor_rl_msgs__msg__State__get_individual_type_description_source(NULL),
    constructed = true;
  }
  return &source_sequence;
}
