#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to quadrotor_rl_msgs__msg__State

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::State::default())
  }
}

impl rosidl_runtime_rs::Message for State {
  type RmwMsg = super::msg::rmw::State;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        relative_goal: msg.relative_goal,
        velocity: msg.velocity,
        orientation: msg.orientation,
        angular_velocity: msg.angular_velocity,
        lidar_distances: msg.lidar_distances,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        relative_goal: msg.relative_goal,
        velocity: msg.velocity,
        orientation: msg.orientation,
        angular_velocity: msg.angular_velocity,
        lidar_distances: msg.lidar_distances,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      relative_goal: msg.relative_goal,
      velocity: msg.velocity,
      orientation: msg.orientation,
      angular_velocity: msg.angular_velocity,
      lidar_distances: msg.lidar_distances,
    }
  }
}


// Corresponds to quadrotor_rl_msgs__msg__Reward

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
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
    pub termination_reason: std::string::String,

}



impl Default for Reward {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::Reward::default())
  }
}

impl rosidl_runtime_rs::Message for Reward {
  type RmwMsg = super::msg::rmw::Reward;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        value: msg.value,
        episode_done: msg.episode_done,
        termination_reason: msg.termination_reason.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      value: msg.value,
      episode_done: msg.episode_done,
        termination_reason: msg.termination_reason.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      value: msg.value,
      episode_done: msg.episode_done,
      termination_reason: msg.termination_reason.to_string(),
    }
  }
}


// Corresponds to quadrotor_rl_msgs__msg__Action

// This struct is not documented.
#[allow(missing_docs)]

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::Action::default())
  }
}

impl rosidl_runtime_rs::Message for Action {
  type RmwMsg = super::msg::rmw::Action;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        use_attitude_mode: msg.use_attitude_mode,
        roll_cmd: msg.roll_cmd,
        pitch_cmd: msg.pitch_cmd,
        yaw_rate_cmd: msg.yaw_rate_cmd,
        thrust_cmd: msg.thrust_cmd,
        thrust_0: msg.thrust_0,
        thrust_1: msg.thrust_1,
        thrust_2: msg.thrust_2,
        thrust_3: msg.thrust_3,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      use_attitude_mode: msg.use_attitude_mode,
      roll_cmd: msg.roll_cmd,
      pitch_cmd: msg.pitch_cmd,
      yaw_rate_cmd: msg.yaw_rate_cmd,
      thrust_cmd: msg.thrust_cmd,
      thrust_0: msg.thrust_0,
      thrust_1: msg.thrust_1,
      thrust_2: msg.thrust_2,
      thrust_3: msg.thrust_3,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      use_attitude_mode: msg.use_attitude_mode,
      roll_cmd: msg.roll_cmd,
      pitch_cmd: msg.pitch_cmd,
      yaw_rate_cmd: msg.yaw_rate_cmd,
      thrust_cmd: msg.thrust_cmd,
      thrust_0: msg.thrust_0,
      thrust_1: msg.thrust_1,
      thrust_2: msg.thrust_2,
      thrust_3: msg.thrust_3,
    }
  }
}


