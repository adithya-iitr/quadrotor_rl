// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from quadrotor_rl_msgs:msg/Reward.idl
// generated code does not contain a copyright notice
#include "quadrotor_rl_msgs/msg/detail/reward__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `termination_reason`
#include "rosidl_runtime_c/string_functions.h"

bool
quadrotor_rl_msgs__msg__Reward__init(quadrotor_rl_msgs__msg__Reward * msg)
{
  if (!msg) {
    return false;
  }
  // value
  // episode_done
  // termination_reason
  if (!rosidl_runtime_c__String__init(&msg->termination_reason)) {
    quadrotor_rl_msgs__msg__Reward__fini(msg);
    return false;
  }
  return true;
}

void
quadrotor_rl_msgs__msg__Reward__fini(quadrotor_rl_msgs__msg__Reward * msg)
{
  if (!msg) {
    return;
  }
  // value
  // episode_done
  // termination_reason
  rosidl_runtime_c__String__fini(&msg->termination_reason);
}

bool
quadrotor_rl_msgs__msg__Reward__are_equal(const quadrotor_rl_msgs__msg__Reward * lhs, const quadrotor_rl_msgs__msg__Reward * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // value
  if (lhs->value != rhs->value) {
    return false;
  }
  // episode_done
  if (lhs->episode_done != rhs->episode_done) {
    return false;
  }
  // termination_reason
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->termination_reason), &(rhs->termination_reason)))
  {
    return false;
  }
  return true;
}

bool
quadrotor_rl_msgs__msg__Reward__copy(
  const quadrotor_rl_msgs__msg__Reward * input,
  quadrotor_rl_msgs__msg__Reward * output)
{
  if (!input || !output) {
    return false;
  }
  // value
  output->value = input->value;
  // episode_done
  output->episode_done = input->episode_done;
  // termination_reason
  if (!rosidl_runtime_c__String__copy(
      &(input->termination_reason), &(output->termination_reason)))
  {
    return false;
  }
  return true;
}

quadrotor_rl_msgs__msg__Reward *
quadrotor_rl_msgs__msg__Reward__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__Reward * msg = (quadrotor_rl_msgs__msg__Reward *)allocator.allocate(sizeof(quadrotor_rl_msgs__msg__Reward), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(quadrotor_rl_msgs__msg__Reward));
  bool success = quadrotor_rl_msgs__msg__Reward__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
quadrotor_rl_msgs__msg__Reward__destroy(quadrotor_rl_msgs__msg__Reward * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    quadrotor_rl_msgs__msg__Reward__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
quadrotor_rl_msgs__msg__Reward__Sequence__init(quadrotor_rl_msgs__msg__Reward__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__Reward * data = NULL;

  if (size) {
    data = (quadrotor_rl_msgs__msg__Reward *)allocator.zero_allocate(size, sizeof(quadrotor_rl_msgs__msg__Reward), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = quadrotor_rl_msgs__msg__Reward__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        quadrotor_rl_msgs__msg__Reward__fini(&data[i - 1]);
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
quadrotor_rl_msgs__msg__Reward__Sequence__fini(quadrotor_rl_msgs__msg__Reward__Sequence * array)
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
      quadrotor_rl_msgs__msg__Reward__fini(&array->data[i]);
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

quadrotor_rl_msgs__msg__Reward__Sequence *
quadrotor_rl_msgs__msg__Reward__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__Reward__Sequence * array = (quadrotor_rl_msgs__msg__Reward__Sequence *)allocator.allocate(sizeof(quadrotor_rl_msgs__msg__Reward__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = quadrotor_rl_msgs__msg__Reward__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
quadrotor_rl_msgs__msg__Reward__Sequence__destroy(quadrotor_rl_msgs__msg__Reward__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    quadrotor_rl_msgs__msg__Reward__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
quadrotor_rl_msgs__msg__Reward__Sequence__are_equal(const quadrotor_rl_msgs__msg__Reward__Sequence * lhs, const quadrotor_rl_msgs__msg__Reward__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!quadrotor_rl_msgs__msg__Reward__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
quadrotor_rl_msgs__msg__Reward__Sequence__copy(
  const quadrotor_rl_msgs__msg__Reward__Sequence * input,
  quadrotor_rl_msgs__msg__Reward__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(quadrotor_rl_msgs__msg__Reward);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    quadrotor_rl_msgs__msg__Reward * data =
      (quadrotor_rl_msgs__msg__Reward *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!quadrotor_rl_msgs__msg__Reward__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          quadrotor_rl_msgs__msg__Reward__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!quadrotor_rl_msgs__msg__Reward__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
