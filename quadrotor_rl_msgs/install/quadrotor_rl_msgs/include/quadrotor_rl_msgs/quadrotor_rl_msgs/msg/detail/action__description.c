// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from quadrotor_rl_msgs:msg/Action.idl
// generated code does not contain a copyright notice

#include "quadrotor_rl_msgs/msg/detail/action__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_quadrotor_rl_msgs
const rosidl_type_hash_t *
quadrotor_rl_msgs__msg__Action__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0x30, 0x22, 0xb9, 0x30, 0xb2, 0xbf, 0xb7, 0x0d,
      0x31, 0xdb, 0x28, 0xd3, 0xda, 0x74, 0xef, 0x29,
      0xf6, 0x87, 0xf7, 0x23, 0x65, 0x70, 0xce, 0x66,
      0x86, 0x42, 0xa4, 0x6a, 0xfd, 0x7e, 0xad, 0x43,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types

// Hashes for external referenced types
#ifndef NDEBUG
#endif

static char quadrotor_rl_msgs__msg__Action__TYPE_NAME[] = "quadrotor_rl_msgs/msg/Action";

// Define type names, field names, and default values
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__use_attitude_mode[] = "use_attitude_mode";
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__roll_cmd[] = "roll_cmd";
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__pitch_cmd[] = "pitch_cmd";
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__yaw_rate_cmd[] = "yaw_rate_cmd";
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_cmd[] = "thrust_cmd";
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_0[] = "thrust_0";
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_1[] = "thrust_1";
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_2[] = "thrust_2";
static char quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_3[] = "thrust_3";

static rosidl_runtime_c__type_description__Field quadrotor_rl_msgs__msg__Action__FIELDS[] = {
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__use_attitude_mode, 17, 17},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_BOOLEAN,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__roll_cmd, 8, 8},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__pitch_cmd, 9, 9},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__yaw_rate_cmd, 12, 12},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_cmd, 10, 10},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_0, 8, 8},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_1, 8, 8},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_2, 8, 8},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
  {
    {quadrotor_rl_msgs__msg__Action__FIELD_NAME__thrust_3, 8, 8},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
quadrotor_rl_msgs__msg__Action__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {quadrotor_rl_msgs__msg__Action__TYPE_NAME, 28, 28},
      {quadrotor_rl_msgs__msg__Action__FIELDS, 9, 9},
    },
    {NULL, 0, 0},
  };
  if (!constructed) {
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "bool use_attitude_mode\n"
  "float32 roll_cmd\n"
  "float32 pitch_cmd\n"
  "float32 yaw_rate_cmd\n"
  "float32 thrust_cmd\n"
  "float32 thrust_0\n"
  "float32 thrust_1\n"
  "float32 thrust_2\n"
  "float32 thrust_3";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
quadrotor_rl_msgs__msg__Action__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {quadrotor_rl_msgs__msg__Action__TYPE_NAME, 28, 28},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 166, 166},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
quadrotor_rl_msgs__msg__Action__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[1];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 1, 1};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *quadrotor_rl_msgs__msg__Action__get_individual_type_description_source(NULL),
    constructed = true;
  }
  return &source_sequence;
}
