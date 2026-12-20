# travel_photo_analyzer

# travel_photo_analyzer

[![ROS 2 CI](https://github.com/o-wata1024/travel_photo_analyzer/actions/workflows/ros2-ci.yml/badge.svg?branch=main)](https://github.com/o-wata1024/travel_photo_analyzer/actions/workflows/ros2-ci.yml)

## 概要
旅行で撮影した写真のジャンルを記録し、撮影傾向を分析するROS 2パッケージです。

写真のジャンルを入力すると、ジャンル別の枚数や割合を集計し、分析結果を表示します。

## 前提条件
本パッケージを使用するには、以下の環境が必要です。
- Ubuntu
- ROS 2 Jazzy
- Python 3
- colcon
- Git
- pytest（テストを実行する場合）

## インストール方法
ROS 2のワークスペースで以下のコマンドを実行してGitHubからパッケージを取得してください。
```bash
$ mkdir -p ~/ros2_ws/src
$ cd ~/ros2_ws/src
$ git clone https://github.com/o-wata1024/travel_photo_analyzer.git
```

## ビルド方法
ROS 2 Jazzyがインストールされている環境で以下のコマンドを実行してください。

```bash
$ cd ~/ros2_ws
$ source /opt/ros/jazzy/setup.bash
$ colcon build --packages-select travel_photo_analyzer
$ source install/setup.bash
```

## 写真ジャンル
以下の6種類のジャンルに分類します。
- landscape　　　：風景
- food　　　　　：食事
- architecture　　：建物
- people　　　　：人物
- vehicle　　　　：乗り物
- other　　　　　：その他

## 機能
- 写真ジャンルの入力
- 入力されたジャンルのチェック
- ROS 2トピックによるデータ送信
- ジャンル別の撮影枚数・割合の集計
- 最も多いジャンル、最も少ないジャンルの表示

## 使用方法

ターミナルは3つ使用します。
- ターミナル1：分析ノード
- ターミナル2：入力ノード
- ターミナル3：分析サービスの呼び出し

### 1. 分析ノードの起動
ターミナル1で以下のコマンドを実行してください。

```bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 run travel_photo_analyzer photo_analysis
```

### 2. 入力ノードの起動
ターミナル2を開き、以下のコマンドを実行してください。
```bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 run travel_photo_analyzer photo_input
```
表示された入力欄に写真のジャンルを入力します。

### 3. 分析結果の表示
ターミナル3を開き、以下のコマンドを実行してください。
```bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 service call /analyze_photos std_srvs/srv/Trigger "{}"
```
入力された写真の合計枚数、ジャンル別の枚数・割合、最も多いジャンルと最も少ないジャンルなどが表示されます。

## テスト方法
ターミナルで以下のコマンドを実行してください。
```bash
$ cd ~/ros2_ws
$ colcon test --packages-select travel_photo_analyzer
$ colcon test-result --verbose
```

## 使用しているROS 2の機能
- Publisher
- Subscriber
- Service

## ノードと通信内容
### photo_input_node
- 機能　　　　：写真のジャンルを入力し、ROS 2トピックで送信する。
- パブリッシュ：/photo_category
- メッセージ型：std_msgs/msg/String
- 送信内容　　：写真のジャンル（landscape、foodなど）

### photo_analysis_node
- 機能　　　　　：写真ジャンルを受信して集計し、分析結果を返す。
- サブスクライブ：/photo_category
- メッセージ型　：std_msgs/msg/String
- サービス　　　：/analyze_photos
- サービス型　　：std_srvs/srv/Trigger

## ライセンス
MIT License

## 謝辞・参考
本パッケージの作成にはROS 2のament_pythonパッケージテンプレートを使用しています。

テストにはROS 2のament_flake8、ament_pep257、ament_copyrightを使用しています。

また、ROS 2のテンプレートから生成されたテストファイルには、元の著作権表示およびApache License 2.0のライセンス表記を保持しています。
