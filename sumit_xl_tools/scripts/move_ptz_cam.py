#!/usr/bin/env python
import time
import rospy
from math import pi, sin, cos, acos
import random
from robotnik_msgs.msg import ptz
from sensor_msgs.msg import JointState
from geometry_msgs.msg import Twist
"""
Topics To Write on:
type: std_msgs/Float64
/joint_pan_position_controller/command                                                                                                                       
/joint_tilt_position_controller/command


rostopic info /axis_camera/ptz_command                                                                                                      
Type: robotnik_msgs/ptz
# PAN value                                                                                                                                                  
float32 pan                                                                                                                                                  
# Tilt value                                                                                                                                                 
float32 tilt                                                                                                                                                 
# Zoom value                                                                                                                                                 
float32 zoom                                                                                                                                                 
# Flag for relative  movements                                                                                                                               
bool relative
"""

class PTZCamMove(object):

    def __init__(self):
        
        rospy.loginfo("PTZ Cam JointMover Initialising...")
        self.pub_joint_pan_position = rospy.Publisher('/axis_camera/ptz_command',
                                                            ptz,
                                                            queue_size=1)


    def blob_info_callback(self, msg):
        rospy.loginfo("Blob info Detected==>"+str(msg.angular.z))
        turn_value = msg.angular.z
        yaw_actual_pos = self.mira_joint_dictionary.get("yaw_joint")
        next_value = yaw_actual_pos + turn_value
        rospy.loginfo("Move Head to Blob==>"+str(next_value))
        #self.move_mira_yaw_joint(position=next_value)
        self.move_all_joints(roll=0.0, pitch=0.0)

    def move_all_joints(self, roll, pitch):
        angle_roll = Float64()
        angle_roll.data = roll
        angle_pitch = Float64()
        angle_pitch.data = pitch
        
        self.pub_joint_pan_position.publish(angle_roll)
        self.pub_joint_tilt_position.publish(angle_pitch)
        
    def start_loop(self):
        """
        Executed movements in a random way
        :return:
        """
        rospy.loginfo("Hearing Blobs Moving Mira...")
        rospy.spin()



if __name__ == "__main__":
    rospy.init_node('ptz_cam_move_node', anonymous=True, log_level=rospy.WARN)
    jointmover_object = PTZCamMove()
    jointmover_object.start_loop()