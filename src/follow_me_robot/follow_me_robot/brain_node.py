import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool


class BrainNode(Node):

    def __init__(self):
        super().__init__('brain_node')

        self.distance = None
        self.ir_detected = False

        # Subscribe to ultrasonic sensor
        self.ultrasonic_sub = self.create_subscription(
            Float32,
            '/ultrasonic',
            self.ultrasonic_callback,
            10
        )

        # Subscribe to IR sensor
        self.ir_sub = self.create_subscription(
            Bool,
            '/ir',
            self.ir_callback,
            10
        )

        self.timer = self.create_timer(
            1.0, self.check_obstacle)

        self.get_logger().info('Brain node started!')

    def ultrasonic_callback(self, msg):
        self.distance = msg.data

    def ir_callback(self, msg):
        self.ir_detected = msg.data

    def check_obstacle(self):

        if self.distance is None:
            return

        if self.distance < 30 or self.ir_detected:
            self.get_logger().info('NEAR')
        else:
            self.get_logger().info('CLEAR')


def main(args=None):

    rclpy.init(args=args)

    node = BrainNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
