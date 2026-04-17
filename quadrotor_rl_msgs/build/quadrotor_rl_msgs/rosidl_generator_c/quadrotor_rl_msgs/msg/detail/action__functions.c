// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from quadrotor_rl_msgs:msg/Action.idl
// generated code does not contain a copyright notice
#include "quadrotor_rl_msgs/msg/detail/action__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
quadrotor_rl_msgs__msg__Action__init(quadrotor_rl_msgs__msg__Action * msg)
{
  if (!msg) {
    return false;
  }
  // use_attitude_mode
  // roll_cmd
  // pitch_cmd
  // yaw_rate_cmd
  // thrust_cmd
  // thrust_0
  // thrust_1
  // thrust_2
  // thrust_3
  return true;
}

void
quadrotor_rl_msgs__msg__Action__fini(quadrotor_rl_msgs__msg__Action * msg)
{
  if (!msg) {
    return;
  }
  // use_attitude_mode
  // roll_cmd
  // pitch_cmd
  // yaw_rate_cmd
  // thrust_cmd
  // thrust_0
  // thrust_1
  // thrust_2
  // thrust_3
}

bool
quadrotor_rl_msgs__msg__Action__are_equal(const quadrotor_rl_msgs__msg__Action * lhs, const quadrotor_rl_msgs__msg__Action * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // use_attitude_mode
  if (lhs->use_attitude_mode != rhs->use_attitude_mode) {
    return false;
  }
  // roll_cmd
  if (lhs->roll_cmd != rhs->roll_cmd) {
    return false;
  }
  // pitch_cmd
  if (lhs->pitch_cmd != rhs->pitch_cmd) {
    return false;
  }
  // yaw_rate_cmd
  if (lhs->yaw_rate_cmd != rhs->yaw_rate_cmd) {
    return false;
  }
  // thrust_cmd
  if (lhs->thrust_cmd != rhs->thrust_cmd) {
    return false;
  }
  // thrust_0
  if (lhs->thrust_0 != rhs->thrust_0) {
    return false;
  }
  // thrust_1
  if (lhs->thrust_1 != rhs->thrust_1) {
    return false;
  }
  // thrust_2
  if (lhs->thrust_2 != rhs->thrust_2) {
    return false;
  }
  // thrust_3
  if (lhs->thrust_3 != rhs->thrust_3) {
    return false;
  }
  return true;
}

bool
quadrotor_rl_msgs__msg__Action__copy(
  const quadrotor_rl_msgs__msg__Action * input,
  quadrotor_rl_msgs__msg__Action * output)
{
  if (!input || !output) {
    return false;
  }
  // use_attitude_mode
  output->use_attitude_mode = input->use_attitude_mode;
  // roll_cmd
  output->roll_cmd = input->roll_cmd;
  // pitch_cmd
  output->pitch_cmd = input->pitch_cmd;
  // yaw_rate_cmd
  output->yaw_rate_cmd = input->yaw_rate_cmd;
  // thrust_cmd
  output->thrust_cmd = input->thrust_cmd;
  // thrust_0
  output->thrust_0 = input->thrust_0;
  // thrust_1
  output->thrust_1 = input->thrust_1;
  // thrust_2
  output->thrust_2 = input->thrust_2;
  // thrust_3
  output->thrust_3 = input->thrust_3;
  return true;
}

quadrotor_rl_msgs__msg__Action *
quadrotor_rl_msgs__msg__Action__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__Action * msg = (quadrotor_rl_msgs__msg__Action *)allocator.allocate(sizeof(quadrotor_rl_msgs__msg__Action), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(quadrotor_rl_msgs__msg__Action));
  bool success = quadrotor_rl_msgs__msg__Action__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
quadrotor_rl_msgs__msg__Action__destroy(quadrotor_rl_msgs__msg__Action * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    quadrotor_rl_msgs__msg__Action__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
quadrotor_rl_msgs__msg__Action__Sequence__init(quadrotor_rl_msgs__msg__Action__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__Action * data = NULL;

  if (size) {
    data = (quadrotor_rl_msgs__msg__Action *)allocator.zero_allocate(size, sizeof(quadrotor_rl_msgs__msg__Action), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = quadrotor_rl_msgs__msg__Action__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        quadrotor_rl_msgs__msg__Action__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
quadrotor_rl_msgs__msg__Action__Sequence__fini(quadrotor_rl_msgs__msg__Action__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      quadrotor_rl_msgs__msg__Action__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

quadrotor_rl_msgs__msg__Action__Sequence *
quadrotor_rl_msgs__msg__Action__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__Action__Sequence * array = (quadrotor_rl_msgs__msg__Action__Sequence *)allocator.allocate(sizeof(quadrotor_rl_msgs__msg__Action__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = quadrotor_rl_msgs__msg__Action__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
quadrotor_rl_msgs__msg__Action__Sequence__destroy(quadrotor_rl_msgs__msg__Action__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    quadrotor_rl_msgs__msg__Action__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
quadrotor_rl_msgs__msg__Action__Sequence__are_equal(const quadrotor_rl_msgs__msg__Action__Sequence * lhs, const quadrotor_rl_msgs__msg__Action__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!quadrotor_rl_msgs__msg__Action__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
quadrotor_rl_msgs__msg__Action__Sequence__copy(
  const quadrotor_rl_msgs__msg__Action__Sequence * input,
  quadrotor_rl_msgs__msg__Action__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(quadrotor_rl_msgs__msg__Action);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    quadrotor_rl_msgs__msg__Action * data =
      (quadrotor_rl_msgs__msg__Action *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!quadrotor_rl_msgs__msg__Action__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          quadrotor_rl_msgs__msg__Action__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!quadrotor_rl_msgs__msg__Action__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
