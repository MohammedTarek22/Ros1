#!/usr/bin/env python3
import rospy
from lab_2.msg import Num

def talker():
    pub=rospy.Publisher('chatter',Num,queue_size=10)
    rospy.init_node('talker',anonymous=True)
    rate=rospy.Rate(10)
    while not rospy.is_shutdown():
        msg=Num()
        msg.num=1
        pub.publish(msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInternalException:
        pass

