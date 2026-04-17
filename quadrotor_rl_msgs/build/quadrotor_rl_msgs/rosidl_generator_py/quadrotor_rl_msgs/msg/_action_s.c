// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from quadrotor_rl_msgs:msg/Action.idl
// generated code does not contain a copyright notice
#define NPY_NO_DEPRECATED_API NPY_1_7_API_VERSION
#include <Python.h>
#include <stdbool.h>
#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-function"
#endif
#include "numpy/ndarrayobject.h"
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif
#include "rosidl_runtime_c/visibility_control.h"
#include "quadrotor_rl_msgs/msg/detail/action__struct.h"
#include "quadrotor_rl_msgs/msg/detail/action__functions.h"


ROSIDL_GENERATOR_C_EXPORT
bool quadrotor_rl_msgs__msg__action__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[37];
    {
      char * class_name = NULL;
      char * module_name = NULL;
      {
        PyObject * class_attr = PyObject_GetAttrString(_pymsg, "__class__");
        if (class_attr) {
          PyObject * name_attr = PyObject_GetAttrString(class_attr, "__name__");
          if (name_attr) {
            class_name = (char *)PyUnicode_1BYTE_DATA(name_attr);
            Py_DECREF(name_attr);
          }
          PyObject * module_attr = PyObject_GetAttrString(class_attr, "__module__");
          if (module_attr) {
            module_name = (char *)PyUnicode_1BYTE_DATA(module_attr);
            Py_DECREF(module_attr);
          }
          Py_DECREF(class_attr);
        }
      }
      if (!class_name || !module_name) {
        return false;
      }
      snprintf(full_classname_dest, sizeof(full_classname_dest), "%s.%s", module_name, class_name);
    }
    assert(strncmp("quadrotor_rl_msgs.msg._action.Action", full_classname_dest, 36) == 0);
  }
  quadrotor_rl_msgs__msg__Action * ros_message = _ros_message;
  {  // use_attitude_mode
    PyObject * field = PyObject_GetAttrString(_pymsg, "use_attitude_mode");
    if (!field) {
      return false;
    }
    assert(PyBool_Check(field));
    ros_message->use_attitude_mode = (Py_True == field);
    Py_DECREF(field);
  }
  {  // roll_cmd
    PyObject * field = PyObject_GetAttrString(_pymsg, "roll_cmd");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->roll_cmd = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // pitch_cmd
    PyObject * field = PyObject_GetAttrString(_pymsg, "pitch_cmd");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->pitch_cmd = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // yaw_rate_cmd
    PyObject * field = PyObject_GetAttrString(_pymsg, "yaw_rate_cmd");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->yaw_rate_cmd = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // thrust_cmd
    PyObject * field = PyObject_GetAttrString(_pymsg, "thrust_cmd");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->thrust_cmd = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // thrust_0
    PyObject * field = PyObject_GetAttrString(_pymsg, "thrust_0");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->thrust_0 = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // thrust_1
    PyObject * field = PyObject_GetAttrString(_pymsg, "thrust_1");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->thrust_1 = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // thrust_2
    PyObject * field = PyObject_GetAttrString(_pymsg, "thrust_2");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->thrust_2 = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }
  {  // thrust_3
    PyObject * field = PyObject_GetAttrString(_pymsg, "thrust_3");
    if (!field) {
      return false;
    }
    assert(PyFloat_Check(field));
    ros_message->thrust_3 = (float)PyFloat_AS_DOUBLE(field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * quadrotor_rl_msgs__msg__action__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of Action */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("quadrotor_rl_msgs.msg._action");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "Action");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  quadrotor_rl_msgs__msg__Action * ros_message = (quadrotor_rl_msgs__msg__Action *)raw_ros_message;
  {  // use_attitude_mode
    PyObject * field = NULL;
    field = PyBool_FromLong(ros_message->use_attitude_mode ? 1 : 0);
    {
      int rc = PyObject_SetAttrString(_pymessage, "use_attitude_mode", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // roll_cmd
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->roll_cmd);
    {
      int rc = PyObject_SetAttrString(_pymessage, "roll_cmd", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // pitch_cmd
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->pitch_cmd);
    {
      int rc = PyObject_SetAttrString(_pymessage, "pitch_cmd", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // yaw_rate_cmd
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->yaw_rate_cmd);
    {
      int rc = PyObject_SetAttrString(_pymessage, "yaw_rate_cmd", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // thrust_cmd
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->thrust_cmd);
    {
      int rc = PyObject_SetAttrString(_pymessage, "thrust_cmd", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // thrust_0
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->thrust_0);
    {
      int rc = PyObject_SetAttrString(_pymessage, "thrust_0", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // thrust_1
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->thrust_1);
    {
      int rc = PyObject_SetAttrString(_pymessage, "thrust_1", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // thrust_2
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->thrust_2);
    {
      int rc = PyObject_SetAttrString(_pymessage, "thrust_2", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // thrust_3
    PyObject * field = NULL;
    field = PyFloat_FromDouble(ros_message->thrust_3);
    {
      int rc = PyObject_SetAttrString(_pymessage, "thrust_3", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
