// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from quadrotor_rl_msgs:msg/State.idl
// generated code does not contain a copyright notice
#include "quadrotor_rl_msgs/msg/detail/state__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
quadrotor_rl_msgs__msg__State__init(quadrotor_rl_msgs__msg__State * msg)
{
  if (!msg) {
    return false;
  }
  // relative_goal
  // velocity
  // orientation
  // angular_velocity
  // lidar_distances
  return true;
}

void
quadrotor_rl_msgs__msg__State__fini(quadrotor_rl_msgs__msg__State * msg)
{
  if (!msg) {
    return;
  }
  // relative_goal
  // velocity
  // orientation
  // angular_velocity
  // lidar_distances
}

bool
quadrotor_rl_msgs__msg__State__are_equal(const quadrotor_rl_msgs__msg__State * lhs, const quadrotor_rl_msgs__msg__State * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // relative_goal
  for (size_t i = 0; i < 3; ++i) {
    if (lhs->relative_goal[i] != rhs->relative_goal[i]) {
      return false;
    }
  }
  // velocity
  for (size_t i = 0; i < 3; ++i) {
    if (lhs->velocity[i] != rhs->velocity[i]) {
      return false;
    }
  }
  // orientation
  for (size_t i = 0; i < 4; ++i) {
    if (lhs->orientation[i] != rhs->orientation[i]) {
      return false;
    }
  }
  // angular_velocity
  for (size_t i = 0; i < 3; ++i) {
    if (lhs->angular_velocity[i] != rhs->angular_velocity[i]) {
      return false;
    }
  }
  // lidar_distances
  for (size_t i = 0; i < 4; ++i) {
    if (lhs->lidar_distances[i] != rhs->lidar_distances[i]) {
      return false;
    }
  }
  return true;
}

bool
quadrotor_rl_msgs__msg__State__copy(
  const quadrotor_rl_msgs__msg__State * input,
  quadrotor_rl_msgs__msg__State * output)
{
  if (!input || !output) {
    return false;
  }
  // relative_goal
  for (size_t i = 0; i < 3; ++i) {
    output->relative_goal[i] = input->relative_goal[i];
  }
  // velocity
  for (size_t i = 0; i < 3; ++i) {
    output->velocity[i] = input->velocity[i];
  }
  // orientation
  for (size_t i = 0; i < 4; ++i) {
    output->orientation[i] = input->orientation[i];
  }
  // angular_velocity
  for (size_t i = 0; i < 3; ++i) {
    output->angular_velocity[i] = input->angular_velocity[i];
  }
  // lidar_distances
  for (size_t i = 0; i < 4; ++i) {
    output->lidar_distances[i] = input->lidar_distances[i];
  }
  return true;
}

quadrotor_rl_msgs__msg__State *
quadrotor_rl_msgs__msg__State__create(void)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__State * msg = (quadrotor_rl_msgs__msg__State *)allocator.allocate(sizeof(quadrotor_rl_msgs__msg__State), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(quadrotor_rl_msgs__msg__State));
  bool success = quadrotor_rl_msgs__msg__State__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
quadrotor_rl_msgs__msg__State__destroy(quadrotor_rl_msgs__msg__State * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    quadrotor_rl_msgs__msg__State__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
quadrotor_rl_msgs__msg__State__Sequence__init(quadrotor_rl_msgs__msg__State__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__State * data = NULL;

  if (size) {
    data = (quadrotor_rl_msgs__msg__State *)allocator.zero_allocate(size, sizeof(quadrotor_rl_msgs__msg__State), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = quadrotor_rl_msgs__msg__State__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        quadrotor_rl_msgs__msg__State__fini(&data[i - 1]);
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
quadrotor_rl_msgs__msg__State__Sequence__fini(quadrotor_rl_msgs__msg__State__Sequence * array)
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
      quadrotor_rl_msgs__msg__State__fini(&array->data[i]);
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

quadrotor_rl_msgs__msg__State__Sequence *
quadrotor_rl_msgs__msg__State__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  quadrotor_rl_msgs__msg__State__Sequence * array = (quadrotor_rl_msgs__msg__State__Sequence *)allocator.allocate(sizeof(quadrotor_rl_msgs__msg__State__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = quadrotor_rl_msgs__msg__State__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
quadrotor_rl_msgs__msg__State__Sequence__destroy(quadrotor_rl_msgs__msg__State__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    quadrotor_rl_msgs__msg__State__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
quadrotor_rl_msgs__msg__State__Sequence__are_equal(const quadrotor_rl_msgs__msg__State__Sequence * lhs, const quadrotor_rl_msgs__msg__State__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!quadrotor_rl_msgs__msg__State__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
quadrotor_rl_msgs__msg__State__Sequence__copy(
  const quadrotor_rl_msgs__msg__State__Sequence * input,
  quadrotor_rl_msgs__msg__State__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(quadrotor_rl_msgs__msg__State);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    quadrotor_rl_msgs__msg__State * data =
      (quadrotor_rl_msgs__msg__State *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!quadrotor_rl_msgs__msg__State__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          quadrotor_rl_msgs__msg__State__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!quadrotor_rl_msgs__msg__State__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
