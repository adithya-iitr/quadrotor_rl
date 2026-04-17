#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "quadrotor_rl_msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__quadrotor_rl_msgs__msg__State() -> *const std::ffi::c_void;
}

#[link(name = "quadrotor_rl_msgs__rosidl_generator_c")]
extern "C" {
    fn quadrotor_rl_msgs__msg__State__init(msg: *mut State) -> bool;
    fn quadrotor_rl_msgs__msg__State__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<State>, size: usize) -> bool;
    fn quadrotor_rl_msgs__msg__State__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<State>);
    fn quadrotor_rl_msgs__msg__State__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<State>, out_seq: *mut rosidl_runtime_rs::Sequence<State>) -> bool;
}

// Corresponds to quadrotor_rl_msgs__msg__State
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct State {

    // This member is not documented.
    #[allow(missing_docs)]
    pub relative_goal: [f32; 3],


    // This member is not documented.
    #[allow(missing_docs)]
    pub velocity: [f32; 3],


    // This member is not documented.
    #[allow(missing_docs)]
    pub orientation: [f32; 4],


    // This member is not documented.
    #[allow(missing_docs)]
    pub angular_velocity: [f32; 3],


    // This member is not documented.
    #[allow(missing_docs)]
    pub lidar_distances: [f32; 4],

}



impl Default for State {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !quadrotor_rl_msgs__msg__State__init(&mut msg as *mut _) {
        panic!("Call to quadrotor_rl_msgs__msg__State__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for State {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__State__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__State__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__State__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for State {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for State where Self: Sized {
  const TYPE_NAME: &'static str = "quadrotor_rl_msgs/msg/State";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__quadrotor_rl_msgs__msg__State() }
  }
}


#[link(name = "quadrotor_rl_msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__quadrotor_rl_msgs__msg__Reward() -> *const std::ffi::c_void;
}

#[link(name = "quadrotor_rl_msgs__rosidl_generator_c")]
extern "C" {
    fn quadrotor_rl_msgs__msg__Reward__init(msg: *mut Reward) -> bool;
    fn quadrotor_rl_msgs__msg__Reward__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<Reward>, size: usize) -> bool;
    fn quadrotor_rl_msgs__msg__Reward__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<Reward>);
    fn quadrotor_rl_msgs__msg__Reward__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<Reward>, out_seq: *mut rosidl_runtime_rs::Sequence<Reward>) -> bool;
}

// Corresponds to quadrotor_rl_msgs__msg__Reward
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct Reward {

    // This member is not documented.
    #[allow(missing_docs)]
    pub value: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub episode_done: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub termination_reason: rosidl_runtime_rs::String,

}



impl Default for Reward {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !quadrotor_rl_msgs__msg__Reward__init(&mut msg as *mut _) {
        panic!("Call to quadrotor_rl_msgs__msg__Reward__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for Reward {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__Reward__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__Reward__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__Reward__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for Reward {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for Reward where Self: Sized {
  const TYPE_NAME: &'static str = "quadrotor_rl_msgs/msg/Reward";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__quadrotor_rl_msgs__msg__Reward() }
  }
}


#[link(name = "quadrotor_rl_msgs__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__quadrotor_rl_msgs__msg__Action() -> *const std::ffi::c_void;
}

#[link(name = "quadrotor_rl_msgs__rosidl_generator_c")]
extern "C" {
    fn quadrotor_rl_msgs__msg__Action__init(msg: *mut Action) -> bool;
    fn quadrotor_rl_msgs__msg__Action__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<Action>, size: usize) -> bool;
    fn quadrotor_rl_msgs__msg__Action__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<Action>);
    fn quadrotor_rl_msgs__msg__Action__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<Action>, out_seq: *mut rosidl_runtime_rs::Sequence<Action>) -> bool;
}

// Corresponds to quadrotor_rl_msgs__msg__Action
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct Action {

    // This member is not documented.
    #[allow(missing_docs)]
    pub use_attitude_mode: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub roll_cmd: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub pitch_cmd: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub yaw_rate_cmd: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub thrust_cmd: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub thrust_0: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub thrust_1: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub thrust_2: f32,


    // This member is not documented.
    #[allow(missing_docs)]
    pub thrust_3: f32,

}



impl Default for Action {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !quadrotor_rl_msgs__msg__Action__init(&mut msg as *mut _) {
        panic!("Call to quadrotor_rl_msgs__msg__Action__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for Action {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__Action__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__Action__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { quadrotor_rl_msgs__msg__Action__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for Action {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for Action where Self: Sized {
  const TYPE_NAME: &'static str = "quadrotor_rl_msgs/msg/Action";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__quadrotor_rl_msgs__msg__Action() }
  }
}


