// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice

#include "quadrotor_rl_msgs/msg/detail/reward__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_quadrotor_rl_msgs
const rosidl_type_hash_t *
quadrotor_rl_msgs__msg__Reward__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0x4f, 0x99, 0x0f, 0xf2, 0xe6, 0xe0, 0x3f, 0xb3,
      0x78, 0x76, 0x19, 0xf9, 0xcc, 0x72, 0x24, 0xe9,
      0xfc, 0xc5, 0x0f, 0xb1, 0x97, 0xb6, 0xd6, 0x2e,
      0xf2, 0x26, 0xfb, 0xab, 0x6a, 0x46, 0xc9, 0xc3,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types

// Hashes for external referenced types
#ifndef NDEBUG
#endif

static char quadrotor_rl_msgs__msg__Reward__TYPE_NAME[] = "quadrotor_rl_msgs/msg/Reward";

// Define type names, field names, and default values
static char quadrotor_rl_msgs__msg__Reward__FIELD_NAME__value[] = "value";
static char quadrotor_rl_msgs__msg__Reward__FIELD_NAME__episode_done[] = "episode_done";
static char quadrotor_rl_msgs__msg__Reward__FIELD_NAME__termination_reason[] = "termination_reason";

static rosidl_runtime_c__type_description__Field quadrotor_rl_msgs__msg__Reward__FIELDS[] = {
  {
    {quadrotor_rl_msgs__msg__Reward__FIELD_NAME__value, 5, 5},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Reward__FIELD_NAME__episode_done, 12, 12},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_BOOLEAN,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Reward__FIELD_NAME__termination_reason, 18, 18},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_STRING,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
quadrotor_rl_msgs__msg__Reward__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {quadrotor_rl_msgs__msg__Reward__TYPE_NAME, 28, 28},
      {quadrotor_rl_msgs__msg__Reward__FIELDS, 3, 3},
    },
    {NULL, 0, 0},
  };
  if (!constructed) {
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "float32 value\n"
  "bool episode_done\n"
  "string termination_reason";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
quadrotor_rl_msgs__msg__Reward__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {quadrotor_rl_msgs__msg__Reward__TYPE_NAME, 28, 28},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 58, 58},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
quadrotor_rl_msgs__msg__Reward__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[1];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 1, 1};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *quadrotor_rl_msgs__msg__Reward__get_individual_type_description_source(NULL),
    constructed = true;
  }
  return &source_sequence;
}
