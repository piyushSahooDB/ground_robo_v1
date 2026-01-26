import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
import math

from sensor_msgs.msg import Imu
from rosgraph_msgs.msg import Clock


class Vel_pub(Node):
    def __init__(self):
        super().__init__("vel_pub_node")
        self.pub=self.create_publisher(Twist,"/cmd_vel",10)
        self.timer_1=self.create_timer(0.1,self.straight)
       # self.timer_2=self.create_timer(4,self.right_turn)
        self.get_logger().info("VELOCITY PUBLISHING")
        self.start_time=None
        
        self.clock_time=self.create_subscription(Clock,"/clock",self.clock_sub,10)



    def clock_sub(self,clock_output:Clock):
        self.current_time=(clock_output.clock.sec + clock_output.clock.nanosec*1e-9)

        if self.start_time==None:
            self.start_time=self.current_time
        
        self.time_elapsed=self.current_time-self.start_time

    def straight(self):
        go_straight=Twist()
        go_straight.linear.x=4.0

        turn_right=Twist()
        turn_right.angular.z=(math.pi)/2  

        reverse_gear=Twist()
        reverse_gear.linear.x=-4.0

        if self.time_elapsed in range(1.9,2.1):
            self.pub.publish(go_straight)
        else:
            self.pub.publish(reverse_gear)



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