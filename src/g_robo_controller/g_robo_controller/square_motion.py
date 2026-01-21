import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class SquareDriver(Node):
    def __init__(self):
        super().__init__('square_motion')
        self.get_logger().info("SQUARE MOTION")
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.control)
        self.count=0

    def control(self):
        straight=Twist()
        straight.linear.x=1.0

        pause=Twist()


        right_turn=Twist()
        right_turn.angular.z=(math.pi)/2

        
        if self.count in range(11):
            self.count+=1
            self.pub.publish(straight)

        elif self.count in range(11,21):
            self.pub.publish(pause)
            self.count+=1

        elif self.count in range(21,32):
            self.pub.publish(right_turn)
            self.count+=1

        elif self.count in range(32,41):
            self.pub.publish(pause)
            self.count=0

        pass
        

def main():
    rclpy.init()
    square_motion=SquareDriver()
    rclpy.spin(square_motion)
    rclpy.shutdown()