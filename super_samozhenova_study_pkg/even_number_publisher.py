#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__('even_pub')

        self.declare_parameter('publish_frequency', 10.0)
        self.declare_parameter('overflow_threshold', 100)
        self.declare_parameter('topic_name', 'even_numbers')

        self.freq = self.get_parameter('publish_frequency').value
        self.threshold = self.get_parameter('overflow_threshold').value
        self.topic_name = self.get_parameter('topic_name').value

        self.publisher = self.create_publisher(Int32, self.topic_name, 10)
        self.overflow_publisher = self.create_publisher(Int32, 'overflow', 10)
        self.number = 0
        self.timer = self.create_timer(1.0 / self.freq, self.timer_callback)

    def timer_callback(self):
        msg = Int32()
        msg.data = self.number
        self.publisher.publish(msg)

        self.get_logger().info(f'Отправлено число: {msg.data}')

        self.number += 2

        if self.number >= self.threshold:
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
