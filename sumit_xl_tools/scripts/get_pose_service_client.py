#! /usr/bin/env python

import rospy
from std_srvs.srv import Empty, EmptyRequest # you import the service message python classes generated from Empty.srv.
import sys 

rospy.init_node('pose_sumitxl_service_client') # Initialise a ROS node with the name service_client
rospy.wait_for_service('/get_pose_sumitxl_service') # Wait for the service client /gazebo/delete_model to be running
getpose_sumitxl_service_client = rospy.ServiceProxy('/get_pose_sumitxl_service', Empty) # Create the connection to the service
request_msg = EmptyRequest() # Create an object of type DeleteModelRequest
result = getpose_sumitxl_service_client(request_msg) # Send through the connection the name of the object to be deleted by the service
print result # Print the result given by the service called