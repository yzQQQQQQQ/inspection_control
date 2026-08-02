import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class VelocityMonitor(Node):

    def __init__(self):
        super().__init__('velocity_monitor')

        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.velocity_callback,
            10
        )

    def velocity_callback(self, message):
        self.get_logger().info(
            f'收到速度：linear.x={message.linear.x}, '
            f'angular.z={message.angular.z}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = VelocityMonitor()
    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
