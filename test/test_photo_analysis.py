# Copyright (c) 2026 owtr
# SPDX-License-Identifier: MIT

import pytest
import rclpy

from std_msgs.msg import String
from std_srvs.srv import Trigger

from travel_photo_analyzer.photo_analysis_node import (
    PhotoAnalysisNode
)


@pytest.fixture
def node():
    rclpy.init()
    test_node = PhotoAnalysisNode()

    yield test_node

    test_node.destroy_node()
    rclpy.shutdown()


def test_category_callback(node):
    """正常なジャンルを受信できるか確認する."""
    msg = String()
    msg.data = 'food'

    node.category_callback(msg)

    assert node.photo_counts['food'] == 1


def test_unknown_category(node):
    """不明なジャンルを受信しても集計されないか確認する."""
    msg = String()
    msg.data = 'unknown'

    node.category_callback(msg)

    assert sum(node.photo_counts.values()) == 0


def test_analyze_empty(node):
    """写真データがない場合の処理を確認する."""
    request = Trigger.Request()
    response = Trigger.Response()

    result = node.analyze_callback(request, response)

    assert result.success is False
    assert 'まだ写真データがありません' in result.message


def test_analyze_photos(node):
    """写真の枚数と分析結果が正しく表示されるか確認する."""
    node.photo_counts['landscape'] = 2
    node.photo_counts['food'] = 1

    request = Trigger.Request()
    response = Trigger.Response()

    result = node.analyze_callback(request, response)

    assert result.success is True
    assert '合計枚数: 3枚' in result.message
    assert '風景: 2枚' in result.message
    assert '食事: 1枚' in result.message
    assert '最も多いジャンル: 風景' in result.message
