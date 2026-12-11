# travel_photo_analyzer

## 概要
旅行で撮影した写真のジャンルを記録し、撮影傾向を分析するROS 2パッケージです。

写真のジャンルを入力すると、ジャンル別の枚数や割合を集計し、分析結果を表示します。

## 動作環境
- Ubuntu

- ROS 2 Jazzy

- Python3

- pytest

## 写真ジャンル
以下の6種類のジャンルに分類します。

- landscape : 風景

- food : 食事

- architecture : 建物

- people : 人物

- vehicle : 乗り物

- other : その他

## 使用方法

### 1.ビルド
``` 
cd ~/ros2_ws

colcon build

source install/setup.bash

```
