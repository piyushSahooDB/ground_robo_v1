import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time
import math

class SquareMotion(Node):
    def __init__(self):
        super().__init__('square_motion_node')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.run)
        self.get_logger().info("SQUARE 2 MOTION")

        self.state = 0
        self.start_time = time.time()
        self.side_count = 0

        # Tunables
        self.linear_speed = 0.2        # m/s
        self.angular_speed = 0.5       # rad/s
        self.side_length = 1.0         # meters

        self.forward_time = self.side_length / self.linear_speed
        self.turn_time = (math.pi / 2) / self.angular_speed

    def run(self):
        msg = Twist()
        elapsed = time.time() - self.start_time

        # Move straight
        if self.state == 0:
            if elapsed < self.forward_time:
                msg.linear.x = self.linear_speed
            else:
                self.state = 1
                self.start_time = time.time()

        # Rotate 90 degrees
        elif self.state == 1:
            if elapsed < self.turn_time:
                msg.angular.z = self.angular_speed
            else:
                self.state = 0
                self.start_time = time.time()
                self.side_count += 1

        # Stop after square
        if self.side_count >= 4:
            msg = Twist()
            self.pub.publish(msg)
            self.get_logger().info("Square completed")
            rclpy.shutdown()
            return

        self.pub.publish(msg)


def main():
    rclpy.init()
    node = SquareMotion()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
