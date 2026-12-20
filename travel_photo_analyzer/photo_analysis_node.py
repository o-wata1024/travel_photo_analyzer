# Copyright (c) 2026 owtr
# SPDX-License-Identifier: MIT

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from std_srvs.srv import Trigger


class PhotoAnalysisNode(Node):

    def __init__(self):
        super().__init__('photo_analysis_node')

        self.photo_counts = {
            'landscape': 0,
            'food': 0,
            'architecture': 0,
            'people': 0,
            'vehicle': 0,
            'other': 0
        }

        self.subscription = self.create_subscription(
            String,
            'photo_category',
            self.category_callback,
            10
        )

        self.service = self.create_service(
            Trigger,
            'analyze_photos',
            self.analyze_callback
        )

        self.get_logger().info('Photo Analysis Node started')

    def category_callback(self, msg):
        category = msg.data

        if category in self.photo_counts:
            self.photo_counts[category] += 1
            self.get_logger().info(
                f'Received: {category}'
            )
        else:
            self.get_logger().warning(
                f'Unknown category: {category}'
            )

    def analyze_callback(self, request, response):
        total = sum(self.photo_counts.values())

        if total == 0:
            response.success = False
            response.message = 'まだ写真データがありません。'
            return response

        most_common = max(
            self.photo_counts,
            key=self.photo_counts.get
        )

        least_common = min(
            self.photo_counts,
            key=self.photo_counts.get
        )

        lines = [
            '写真ジャンルの分析結果',
            f'合計枚数: {total}枚',
            ''
        ]

        category_names = {
            'landscape': '風景',
            'food': '食事',
            'architecture': '建物',
            'people': '人物',
            'vehicle': '乗り物',
            'other': 'その他'
            }

        for category, count in self.photo_counts.items():
            percentage = count / total * 100
            lines.append(
                f'{category_names[category]}: '
                f'{count}枚 ({percentage:.1f}%)'
            )

        lines.extend([
            '',
            f'最も多いジャンル: {category_names[most_common]}',
            f'最も少ないジャンル: {category_names[least_common]}'
        ])

        response.success = True
        response.message = '\n'.join(lines)

        self.get_logger().info('\n' + response.message)

        return response


def main(args=None):
    rclpy.init(args=args)

    node = PhotoAnalysisNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
