import tkinter as tk
from tkinter import scrolledtext

from ai_client import AIChatClient


class EmojiGenerator(AIChatClient):
    """テキストの内容を適切に言い表している絵文字に変換するクラス"""

    SYSTEM_PROMPT = "テキストの内容を適切に言い表している絵文字を3～5個、出力してください。"

    def generate(self, user_text: str) -> str:
        """絵文字変換

        Args:
            user_text (str): 入力テキスト

        Returns:
            str: 変換された絵文字列
        """
        messages = [
            {"role": "system", "content": self.SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ]
        try:
            return self.chat(messages)
        except Exception as e:
            return f"（エラー）{e}"


class EmojiGenApp:
    """GUI"""

    def __init__(self, root: tk.Tk):
        """コンストラクタ

        Args:
            root (tk.Tk): ルートウィンドウ
        """
        self.root = root
        self.root.title("絵文字生成ツール")
        self.generator = EmojiGenerator()

        # 入力欄ラベル
        tk.Label(root, text="入力欄 (複数行可):").pack(pady=(10, 0))

        # 入力欄 (複数行)
        self.input_text = scrolledtext.ScrolledText(root, width=60, height=8, wrap=tk.WORD, font=("Yu Gothic UI", 12))
        self.input_text.pack(padx=10, pady=5)

        # 絵文字変換ボタン
        self.convert_button = tk.Button(root, text="絵文字変換", command=self.convert_emoji, width=20, height=2)
        self.convert_button.pack(pady=10)

        # 変換結果ラベル
        tk.Label(root, text="変換結果 (コピー可):").pack(pady=(5, 0))

        # 変換結果 (1行、読み取り専用だがコピー可能)
        self.result_text = tk.Entry(root, width=20, state="readonly", font=("Segoe UI Emoji", 18))
        self.result_text.pack(padx=10, pady=(5, 10))

    def convert_emoji(self):
        """入力欄からテキストを取得し、絵文字生成して結果に表示する"""
        user_input = self.input_text.get("1.0", tk.END).strip()
        if not user_input:
            self.set_result("（入力がありません）")
            return

        # ボタンを無効化して処理中表示
        self.convert_button.config(state="disabled", text="変換中...")
        self.root.update_idletasks()

        # 絵文字生成
        reply = self.generator.generate(user_input)

        # 結果を表示
        self.set_result(reply)

        # ボタンを再度有効化
        self.convert_button.config(state="normal", text="絵文字変換")

    def set_result(self, text: str):
        """変換結果フィールドに文字列を設定する

        Args:
            text (str): 設定する文字列
        """
        self.result_text.config(state="normal")
        self.result_text.delete(0, tk.END)
        self.result_text.insert(0, text)
        self.result_text.config(state="readonly")


if __name__ == "__main__":
    root = tk.Tk()
    EmojiGenApp(root)  # appインスタンスはrootが保持
    root.mainloop()
