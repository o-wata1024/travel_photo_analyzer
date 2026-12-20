# Copyright (c) 2026 owtr
# SPDX-License-Identifier: MIT

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class PhotoInputNode(Node):

    def __init__(self):
        super().__init__('photo_input_node')

        self.publisher = self.create_publisher(
            String,
            'photo_category',
            10
        )

        self.get_logger().info('Photo Input Node started')

    def input_photo(self):
        allowed_categories = [
            'landscape',
            'food',
            'architecture',
            'people',
            'vehicle',
            'other'
        ]

        while True:
            category = input(
                '写真のジャンルを入力してください: '
            ).strip().lower()

            if category in allowed_categories:
                break

            print(
                '入力が正しくありません。'
                '以下から選んでください。'
            )
            print(', '.join(allowed_categories))

        msg = String()
        msg.data = category

        self.publisher.publish(msg)

        self.get_logger().info(
            f'Published: {category}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = PhotoInputNode()

    try:
        while rclpy.ok():
            node.input_photo()

    except (KeyboardInterrupt, EOFError):
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
