import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class VelocityPublisher(Node):

    def __init__(self):
        super().__init__('velocity_publisher')

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel_raw',
            10
        )

        self.timer = self.create_timer(
            1.0,
            self.publish_velocity
        )

    def publish_velocity(self):
        message = Twist()
        message.linear.x = 0.8
        message.angular.z = 1.2

        self.publisher.publish(message)

        self.get_logger().info(
            f'发布速度：linear.x={message.linear.x}, '
            f'angular.z={message.angular.z}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = VelocityPublisher()
    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
