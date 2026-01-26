import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from rosgraph_msgs.msg import Clock
import math


class SimpleTimerController(Node):

    def __init__(self):
        super().__init__("simple_timer_controller")

        # Publisher
        self.cmd_pub = self.create_publisher(Twist, "/cmd_vel", 10)

        # Clock subscriber (Gazebo time)
        self.clock_sub = self.create_subscription(
            Clock,
            "/clock",
            self.clock_cb,
            10
        )

        # Control loop (10 Hz)
        self.control_timer = self.create_timer(0.1, self.control_loop)

        # ---- Time variables ----
        self.current_time = None
        self.state_start_time = None

        # ---- State machine ----
        # Each state = one side of motion
        # duration is in seconds (based on your calibration)
        self.states = [
            {"name": "SIDE_1", "speed": 4.0,  "duration": 3.0},
            {"name": "SIDE_2", "speed": 4.0,  "duration": 3.0},
            {"name": "SIDE_3", "speed": 4.0,  "duration": 3.0},
            {"name": "SIDE_4", "speed": 4.0,  "duration": 3.0},
            {"name": "REVERSE", "speed": -4.0, "duration": 3.0},
            {"name": "FINAL",   "speed": 4.0,  "duration": 6.0},
        ]

        self.state_index = 0

        self.get_logger().info("Timer-based controller started")

    # ---------------- CLOCK CALLBACK ----------------
    def clock_cb(self, msg: Clock):
        self.current_time = (
            msg.clock.sec +
            msg.clock.nanosec * 1e-9
        )

        if self.state_start_time is None:
            self.state_start_time = self.current_time

    # ---------------- CONTROL LOOP ----------------
    def control_loop(self):

        if self.current_time is None:
            return  # wait for /clock

        state = self.states[self.state_index]
        elapsed = self.current_time - self.state_start_time

        cmd = Twist()

        if elapsed < state["duration"]:
            # Move
            cmd.linear.x = state["speed"]
        else:
            # Side completed
            self.get_logger().info(
                f"Completed {state['name']}"
            )

            cmd.linear.x = 0.0
            self.cmd_pub.publish(cmd)

            # Advance state
            self.state_index += 1
            if self.state_index >= len(self.states):
                self.get_logger().info("Path complete — resetting")
                self.state_index = 0

            # Reset timer for next side
            self.state_start_time = self.current_time
            return

        self.cmd_pub.publish(cmd)


def main():
    rclpy.init()
    node = SimpleTimerController()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
