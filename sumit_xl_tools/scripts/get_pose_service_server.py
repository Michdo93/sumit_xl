#! /usr/bin/env python

import rospy
from std_srvs.srv import Empty, EmptyResponse # you import the service message python classes generated from Empty.srv.
from geometry_msgs.msg import PoseWithCovarianceStamped

"""
# topic: /amcl_pose
# geometry_msgs/PoseWithCovarianceStamped 

std_msgs/Header header                                                                                                                                       
  uint32 seq                                                                                                                                                 
  time stamp                                                                                                                                                 
  string frame_id                                                                                                                                            
geometry_msgs/PoseWithCovariance pose                                                                                                                        
  geometry_msgs/Pose pose                                                                                                                                    
    geometry_msgs/Point position                                                                                                                             
      float64 x                                                                                                                                              
      float64 y                                                                                                                                              
      float64 z                                                                                                                                              
    geometry_msgs/Quaternion orientation                                                                                                                     
      float64 x                                                                                                                                              
      float64 y                                                                                                                                              
      float64 z                                                                                                                                              
      float64 w                                                                                                                                              
  float64[36] covariance
"""

class SummitXLPose(object):
    def __init__(self):
        self.pose_service = rospy.Service('/get_pose_sumitxl_service', Empty , self.pose_service_callback) # create the Service called my_service with the defined callback
        rospy.Subscriber("/amcl_pose", PoseWithCovarianceStamped, self.amcl_pose_callback)
        self.pose_now = PoseWithCovarianceStamped()
        
    def start_loop_service(self):
        rospy.spin() # mantain the service open.
        
    def pose_service_callback(self, request):
        rospy.loginfo(self.pose_now)
        return EmptyResponse() # the service Response class, in this case EmptyResponse
        
    def amcl_pose_callback(self, message):
        self.pose_now = message
        


def startPoseService():
    rospy.init_node('sumitxl_poseservice_server')
    sumitpose = SummitXLPose()
    sumitpose.start_loop_service()

if __name__ == "__main__":
    startPoseService()
    