#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class EvenNumberPublisher(Node):

    def __init__(self):
        super().__init__('even_pub')

        self.publisher = self.create_publisher(
            Int32, 'even_numbers', 10
        )

        self.overflow_publisher = self.create_publisher(
            Int32, 'overflow', 10
        )

        self.number = 0
        self.timer = self.create_timer(0.1, self.timer_callback)

    def timer_callback(self):
        msg = Int32()
        msg.data = self.number
        self.publisher.publish(msg)

        self.get_logger().info(f'Отправлено число: {msg.data}')

        self.number += 2

        if self.number >= 100:
            overflow_msg = Int32()
            overflow_msg.data = self.number
            self.overflow_publisher.publish(overflow_msg)
            self.number = 0


def main(args=None):
    rclpy.init(args=args)
    node = EvenNumberPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
