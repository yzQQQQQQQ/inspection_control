import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_srvs.srv import SetBool


def clamp(value, limit):
    """把value限制在[-limit, +limit]范围内."""
    return max(-limit, min(limit, value))


class VelocityLimiter(Node):

    def __init__(self):
        super().__init__('velocity_limiter')

        self.declare_parameter('max_linear_speed', 0.6)
        self.declare_parameter('max_angular_speed', 1.0)

        self.emergency_stop_enabled = False

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel_raw',
            self.velocity_callback,
            10
        )

        self.stop_service = self.create_service(
            SetBool,
            '/emergency_stop',
            self.emergency_stop_callback
        )

        self.get_logger().info('速度限幅节点已启动')

    def velocity_callback(self, message):
        output = Twist()

        if self.emergency_stop_enabled:
            self.publisher.publish(output)
            self.get_logger().warn('紧急停车已启用，输出速度为0')
            return

        max_linear = self.get_parameter(
            'max_linear_speed'
        ).value
        max_angular = self.get_parameter(
            'max_angular_speed'
        ).value

        output.linear.x = clamp(message.linear.x, max_linear)
        output.angular.z = clamp(message.angular.z, max_angular)

        self.publisher.publish(output)

        self.get_logger().info(
            f'原始速度=({message.linear.x:.2f}, '
            f'{message.angular.z:.2f})，'
            f'输出速度=({output.linear.x:.2f}, '
            f'{output.angular.z:.2f})'
        )

    def emergency_stop_callback(self, request, response):
        self.emergency_stop_enabled = request.data

        if request.data:
            self.publish_zero_velocity()
            response.message = '紧急停车已启用'
        else:
            response.message = '紧急停车已解除'

        response.success = True
        self.get_logger().warn(response.message)
        return response

    def publish_zero_velocity(self):
        self.publisher.publish(Twist())


def main(args=None):
    rclpy.init(args=args)
    node = VelocityLimiter()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.publish_zero_velocity()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
