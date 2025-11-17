import requests


class AIChatClient:
    """生成AIとのチャットを行う汎用クライアント

    Returns:
        _type_: _description_
    """

    API_URL = "http://10.15.142.201:1234/v1/chat/completions"
    MODEL = "gpt-oss:20b"

    def __init__(
        self,
        temperature: float = 0.3,  # ランダム性を低く
        max_tokens: int = 150,  # 出力を短く制限
    ) -> None:
        """コンストラクタ

        Args:
            temperature (float, optional): ランダム性の度合い. Defaults to 0.3.
            max_tokens (int, optional): 最大トークン数. Defaults to 150.
        """
        self.temperature = temperature
        self.max_tokens = max_tokens

    def chat(self, messages: list[dict]) -> str:
        """任意のメッセージを生成AIに送信し、返信テキストを返す

        Args:
            messages (list[dict]): Json形式のメッセージリスト

        Returns:
            str: 生成AIからの返信テキスト
        """
        payload = {
            "model": self.MODEL,
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "stream": False,
        }
        response = requests.post(self.API_URL, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()

        return data["choices"][0]["message"]["content"]


if __name__ == "__main__":
    generator = AIChatClient()
    system_prompt = (
        "あなたは IT系専門学校の 優秀な先生です。"
        "学生は長文を読むのが苦手なので、端的に返答してください。"
        "指定がない限り、質問には日本語で返答してください。"
    )
    user_text = "空が青いのは何故？"
    test_messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_text},
    ]

    try:
        reply = generator.chat(test_messages)
        print("AI Reply:", reply)
    except requests.RequestException as e:
        print("Error during API request:", e)
