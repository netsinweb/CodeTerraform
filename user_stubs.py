# `user_stubs.py` - あなたのためのファイルです。ゲームがこのファイルを上書きすることは決してありません。
# 
# このモジュールには、ゲーム内エディター、VS Code拡張機能、その他のエディターが共通して読み込む型宣言を置きます。`user_stubs`からのインポートはゲーム側では何もしない扱いになるため、実行可能なヘルパーはゲーム内のライブラリに置いてください。型エイリアス、型宣言のみの定義、ライブラリの型の再エクスポートはここに追加します。プレイヤーのスクリプトでは各名前を明示的にインポートしてください。これらはゲームのアップデートや"Regenerate Stubs"を行っても残ります。生成されるAPIスタブはゲームが作成するものなので、直接編集しないでください。代わりにこのファイルを編集してください。
#
# user_stubs.py:
#     from typing import Literal
#     MineralId = Literal["iron_ore", "copper_ore"]
#     type SiteScore = tuple[str, float]
#
# script.py:
#     from user_stubs import MineralId, SiteScore
