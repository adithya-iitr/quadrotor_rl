# generated from rosidl_generator_py/resource/_idl.py.em
# with input from quadrotor_rl_msgs:msg/Action.idl
# generated code does not contain a copyright notice

# This is being done at the module level and not on the instance level to avoid looking
# for the same variable multiple times on each instance. This variable is not supposed to
# change during runtime so it makes sense to only look for it once.
from os import getenv

ros_python_check_fields = getenv('ROS_PYTHON_CHECK_FIELDS', default='')


# Import statements for member types

import builtins  # noqa: E402, I100

import math  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_Action(type):
    """Metaclass of message 'Action'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('quadrotor_rl_msgs')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'quadrotor_rl_msgs.msg.Action')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__action
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__action
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__action
            cls._TYPE_SUPPORT = module.type_support_msg__msg__action
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__action

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class Action(metaclass=Metaclass_Action):
    """Message class 'Action'."""

    __slots__ = [
        '_use_attitude_mode',
        '_roll_cmd',
        '_pitch_cmd',
        '_yaw_rate_cmd',
        '_thrust_cmd',
        '_thrust_0',
        '_thrust_1',
        '_thrust_2',
        '_thrust_3',
        '_check_fields',
    ]

    _fields_and_field_types = {
        'use_attitude_mode': 'boolean',
        'roll_cmd': 'float',
        'pitch_cmd': 'float',
        'yaw_rate_cmd': 'float',
        'thrust_cmd': 'float',
        'thrust_0': 'float',
        'thrust_1': 'float',
        'thrust_2': 'float',
        'thrust_3': 'float',
    }

    # This attribute is used to store an rosidl_parser.definition variable
    # related to the data type of each of the components the message.
    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('boolean'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
        rosidl_parser.definition.BasicType('float'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        if 'check_fields' in kwargs:
            self._check_fields = kwargs['check_fields']
        else:
            self._check_fields = ros_python_check_fields == '1'
        if self._check_fields:
            assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
                'Invalid arguments passed to constructor: %s' % \
                ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.use_attitude_mode = kwargs.get('use_attitude_mode', bool())
        self.roll_cmd = kwargs.get('roll_cmd', float())
        self.pitch_cmd = kwargs.get('pitch_cmd', float())
        self.yaw_rate_cmd = kwargs.get('yaw_rate_cmd', float())
        self.thrust_cmd = kwargs.get('thrust_cmd', float())
        self.thrust_0 = kwargs.get('thrust_0', float())
        self.thrust_1 = kwargs.get('thrust_1', float())
        self.thrust_2 = kwargs.get('thrust_2', float())
        self.thrust_3 = kwargs.get('thrust_3', float())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.get_fields_and_field_types().keys(), self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    if self._check_fields:
                        assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.use_attitude_mode != other.use_attitude_mode:
            return False
        if self.roll_cmd != other.roll_cmd:
            return False
        if self.pitch_cmd != other.pitch_cmd:
            return False
        if self.yaw_rate_cmd != other.yaw_rate_cmd:
            return False
        if self.thrust_cmd != other.thrust_cmd:
            return False
        if self.thrust_0 != other.thrust_0:
            return False
        if self.thrust_1 != other.thrust_1:
            return False
        if self.thrust_2 != other.thrust_2:
            return False
        if self.thrust_3 != other.thrust_3:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def use_attitude_mode(self):
        """Message field 'use_attitude_mode'."""
        return self._use_attitude_mode

    @use_attitude_mode.setter
    def use_attitude_mode(self, value):
        if self._check_fields:
            assert \
                isinstance(value, bool), \
                "The 'use_attitude_mode' field must be of type 'bool'"
        self._use_attitude_mode = value

    @builtins.property
    def roll_cmd(self):
        """Message field 'roll_cmd'."""
        return self._roll_cmd

    @roll_cmd.setter
    def roll_cmd(self, value):
        if self._check_fields:
            assert \
                isinstance(value, float), \
                "The 'roll_cmd' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'roll_cmd' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._roll_cmd = value

    @builtins.property
    def pitch_cmd(self):
        """Message field 'pitch_cmd'."""
        return self._pitch_cmd

    @pitch_cmd.setter
    def pitch_cmd(self, value):
        if self._check_fields:
            assert \
                isinstance(value, float), \
                "The 'pitch_cmd' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'pitch_cmd' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._pitch_cmd = value

    @builtins.property
    def yaw_rate_cmd(self):
        """Message field 'yaw_rate_cmd'."""
        return self._yaw_rate_cmd

    @yaw_rate_cmd.setter
    def yaw_rate_cmd(self, value):
        if self._check_fields:
            assert \
                isinstance(value, float), \
                "The 'yaw_rate_cmd' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'yaw_rate_cmd' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._yaw_rate_cmd = value

    @builtins.property
    def thrust_cmd(self):
        """Message field 'thrust_cmd'."""
        return self._thrust_cmd

    @thrust_cmd.setter
    def thrust_cmd(self, value):
        if self._check_fields:
            assert \
                isinstance(value, float), \
                "The 'thrust_cmd' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'thrust_cmd' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._thrust_cmd = value

    @builtins.property
    def thrust_0(self):
        """Message field 'thrust_0'."""
        return self._thrust_0

    @thrust_0.setter
    def thrust_0(self, value):
        if self._check_fields:
            assert \
                isinstance(value, float), \
                "The 'thrust_0' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'thrust_0' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._thrust_0 = value

    @builtins.property
    def thrust_1(self):
        """Message field 'thrust_1'."""
        return self._thrust_1

    @thrust_1.setter
    def thrust_1(self, value):
        if self._check_fields:
            assert \
                isinstance(value, float), \
                "The 'thrust_1' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'thrust_1' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._thrust_1 = value

    @builtins.property
    def thrust_2(self):
        """Message field 'thrust_2'."""
        return self._thrust_2

    @thrust_2.setter
    def thrust_2(self, value):
        if self._check_fields:
            assert \
                isinstance(value, float), \
                "The 'thrust_2' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'thrust_2' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._thrust_2 = value

    @builtins.property
    def thrust_3(self):
        """Message field 'thrust_3'."""
        return self._thrust_3

    @thrust_3.setter
    def thrust_3(self, value):
        if self._check_fields:
            assert \
                isinstance(value, float), \
                "The 'thrust_3' field must be of type 'float'"
            assert not (value < -3.402823466e+38 or value > 3.402823466e+38) or math.isinf(value), \
                "The 'thrust_3' field must be a float in [-3.402823466e+38, 3.402823466e+38]"
        self._thrust_3 = value
