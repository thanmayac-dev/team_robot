
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool

class SerialBridge(Node):

    def __init__(self):
        super().__init__('serial_bridge')

        self.ultrasonic_pub = self.create_publisher(
            Float32, '/ultrasonic', 10)

        self.ir_pub = self.create_publisher(
            Bool, '/ir', 10)

        self.distance = 50.0

        self.timer = self.create_timer(1.0, self.publish_data)

        self.get_logger().info('Serial bridge started!')

    def publish_data(self):

        ultrasonic_msg = Float32()
        ultrasonic_msg.data = self.distance

        ir_msg = Bool()
        ir_msg.data = self.distance < 20.0

        self.ultrasonic_pub.publish(ultrasonic_msg)
        self.ir_pub.publish(ir_msg)

        self.get_logger().info(
            f'Distance: {self.distance} cm | IR: {ir_msg.data}')

        self.distance -= 10.0

        if self.distance < 10.0:
            self.distance = 50.0

def main(args=None):
    rclpy.init(args=args)

    node = SerialBridge()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
