import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math
from sensor_msgs.msg import Imu
from rosgraph_msgs.msg import Clock
#from sensor_msgs.msg import Image



class Track_Motion_Node(Node):

    def __init__(self):
        super.__init__('track_motion_node')

        #subscriber subscribing to imu data
        self.imu_readings=self.create_subscription(Imu,"/imu",self.imu_data,10)
        
        #self.camera_feed=self.create_subscription(Image,"")
        #publisher publishing velocity
        self.velocity_publisher=self.create_publisher(Twist,"/cmd_vel",10)
        self.timer=self.create_timer(0.1,self.track_motion)

        self.time_readings =self.create_subscription(Clock,"/clock",self.time_elapsed,10)
        self.start_time = None
        self.side_time=1
        
    
    def imu_data(self,imu:Imu):
        self.imu_feed=imu
        
    
    def time_elapsed(self,clock_output:Clock):
        self.gz_clock=clock_output

        self.current_time=clock_output.clock.nanosec* 1e-9 + clock_output.clock.sec

        if self.start_time==None:
            self.start_time=self.current_time

        time_passed=self.current_time-self.start_time

        
    

    def track_motion(self):
        straight=Twist()
        straight.linear.x=1.0
        self.velocity_publisher.publish(straight)
    
def main():

    rclpy.init()
    track_motion_obj=Track_Motion_Node()
    rclpy.spin(track_motion_obj)
    rclpy.close()
