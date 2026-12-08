import rclpy
import math

from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist


class TurtleFollower(Node):

    def __init__(self):

        super().__init__('turtle_follower')

        # Subscribe to leader turtle position
        self.leader_sub = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.leader_callback,
            10
        )

        # Subscribe to follower turtle position
        self.follower_sub = self.create_subscription(
            Pose,
            '/turtle2/pose',
            self.follower_callback,
            10
        )

        # Publisher for follower movement
        self.velocity_pub = self.create_publisher(
            Twist,
            '/turtle2/cmd_vel',
            10
        )

        # Initialize turtle positions
        self.leader_pose = None
        self.follower_pose = None

        # Controller parameters
        self.desired_distance = 1.0
        self.linear_gain = 1.5
        self.angular_gain = 6.0

        # Timer: 20 Hz
        self.timer = self.create_timer(
            0.05,
            self.follow_turtle
        )

        self.get_logger().info(
            'Two Turtle Leader-Follower System Started'
        )

    # Leader position callback
    def leader_callback(self, msg):
        self.leader_pose = msg

    # Follower position callback
    def follower_callback(self, msg):
        self.follower_pose = msg

    # Leader-Follower control algorithm
    def follow_turtle(self):

        if self.leader_pose is None:
            return

        if self.follower_pose is None:
            return

        # Leader coordinates
        x1 = self.leader_pose.x
        y1 = self.leader_pose.y

        # Follower coordinates
        x2 = self.follower_pose.x
        y2 = self.follower_pose.y

        theta2 = self.follower_pose.theta

        # Calculate distance
        dx = x1 - x2
        dy = y1 - y2

        distance = math.sqrt(dx**2 + dy**2)

        # Calculate desired orientation
        desired_angle = math.atan2(dy, dx)

        # Calculate angular error
        angle_error = desired_angle - theta2

        # Normalize angle
        angle_error = math.atan2(
            math.sin(angle_error),
            math.cos(angle_error)
        )

        # Create velocity message
        velocity = Twist()

        # Angular velocity
        velocity.angular.z = max(
            -4.0,
            min(4.0, self.angular_gain * angle_error)
        )

        # Linear velocity
        if distance > self.desired_distance:

            velocity.linear.x = min(
                2.0,
                self.linear_gain *
                (distance - self.desired_distance)
            )

            velocity.linear.x *= max(
                0.0,
                math.cos(angle_error)
            )

        else:

            velocity.linear.x = 0.0

        # Publish velocity command
        self.velocity_pub.publish(velocity)


def main(args=None):

    rclpy.init(args=args)

    node = TurtleFollower()

    try:

        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:

        stop = Twist()
        node.velocity_pub.publish(stop)

        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
