# EmojiGen - 絵文字生成ツール

テキストの内容を適切に表現する絵文字を生成AIで自動生成するGUIアプリケーションです。

## 概要

入力されたテキストを解析し、その内容を適切に言い表す絵文字を3～5個生成します。生成された絵文字はコピーして他のアプリケーションで使用できます。

## 機能

- **複数行テキスト入力**: ScrolledTextウィジェットで長文にも対応
- **AI絵文字変換**: 生成AI（gpt-oss:20b）を使用してテキストから絵文字を生成
- **結果のコピー**: 変換結果は読み取り専用フィールドに表示され、コピー可能
- **処理中表示**: 変換中はボタンが無効化され、処理状況を表示

## ファイル構成

```
EmojiGen/
├── emoji_gen.py      # メインGUIアプリケーション
├── ai_client.py      # 生成AI通信クライアント（基底クラス）
└── README.md         # このファイル
```

## クラス構成

### `AIChatClient` (ai_client.py)
生成AIとの通信を行う汎用基底クラス。

- **定数**:
  - `API_URL`: AI APIのエンドポイント
  - `MODEL`: 使用するAIモデル名
- **メソッド**:
  - `chat(messages)`: メッセージ配列を送信してAIレスポンスを取得

### `EmojiGenerator` (emoji_gen.py)
`AIChatClient`を継承した絵文字生成専用クラス。

- **定数**:
  - `SYSTEM_PROMPT`: 絵文字生成用のシステムプロンプト
- **メソッド**:
  - `generate(user_text)`: テキストを絵文字に変換

### `EmojiGenApp` (emoji_gen.py)
tkinterベースのGUIアプリケーション。

- **コンポーネント**:
  - 入力欄（ScrolledText）: 複数行テキスト入力
  - 絵文字変換ボタン: 変換処理を実行
  - 変換結果（Entry）: 生成された絵文字を表示

## 使用方法

### 1. 環境構築

```powershell
# 仮想環境のアクティベート（既存の場合）
.\.venv\Scripts\Activate.ps1

# 必要なパッケージをインストール
pip install requests
```

### 2. 実行

```powershell
python emoji_gen.py
```

または仮想環境のPythonを直接指定:

```powershell
.\.venv\Scripts\python.exe .\emoji_gen.py
```

### 3. 操作手順

1. 上部のテキストボックスに変換したい文章を入力
2. 「絵文字変換」ボタンをクリック
3. 下部の結果フィールドに絵文字が表示されます
4. 結果をクリックして選択し、Ctrl+Cでコピー

## カスタマイズ

### フォント変更

`emoji_gen.py`の58行目でフォントとサイズを変更できます:

```python
self.result_text = tk.Entry(root, width=20, state="readonly", font=("Segoe UI Emoji", 18))
```

- **フォント例**: `"Segoe UI Emoji"`, `"メイリオ"`, `"Yu Gothic UI"`
- **サイズ**: 整数値（例: 14, 16, 18）

### プロンプト変更

絵文字の生成ルールを変更する場合は、`EmojiGenerator`クラスの`SYSTEM_PROMPT`を編集:

```python
SYSTEM_PROMPT = "テキストの内容を適切に言い表している絵文字を3～5個、出力してください。"
```

## 依存関係

- Python 3.7+
- tkinter（標準ライブラリ）
- requests

## エラーハンドリング

- 入力が空の場合: 「（入力がありません）」を表示
- API通信エラー: 「（エラー）{エラー内容}」を表示
- 変換中はボタンが無効化され、連続クリックを防止

## ライセンス

このプロジェクトの利用条件については、AIタスクフォースにお問い合わせください。