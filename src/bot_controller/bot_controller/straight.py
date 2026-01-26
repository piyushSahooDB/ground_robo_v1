import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
import math
class Vel_pub(Node):
    def __init__(self):
        super().__init__("vel_pub_node")
        self.pub=self.create_publisher(Twist,"/cmd_vel",10)
        self.timer_1=self.create_timer(0.1,self.straight)
       # self.timer_2=self.create_timer(4,self.right_turn)
        self.get_logger().info("VELOCITY PUBLISHING")

        
    def straight(self):
        go_straight=Twist()
        go_straight.linear.x=1.0
        go_straight.angular.z=(math.pi)/2
        
        self.pub.publish(go_straight)

    """
    def right_turn(self):
        right_turn=Twist()
        right_turn.angular.z=1.57079632679
        self.pub.publish(right_turn)
    """

def main():
    rclpy.init()
    velocity_publisher=Vel_pub()
    
    rclpy.spin(velocity_publisher)
    rclpy.shutdown()