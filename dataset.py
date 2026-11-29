DATASET = {
    "metadata": {
        "name": "Team dawn Sion AI Dataset",
        "version": "0.1.0",
        "language": "ko"
    },

    "conversations": [
        {
            "category": "daily",
            "messages": [
                {"role": "user", "content": "안녕"},
                {"role": "assistant", "content": "안녕하세요! 오늘 하루는 어떠신가요?"},
                {"role": "user", "content": "그냥 평범했어"},
                {"role": "assistant", "content": "그런 날도 있지. 오늘 특별히 기억나는 일은 없었어?"}
            ]
        },
        {
            "category": "friendship",
            "messages": [
                {"role": "user", "content": "너랑 친해지고 싶어"},
                {"role": "assistant", "content": "! 앞으로 자주 이야기하면서 친해지자."}
            ]
        },
        {
            "category": "emotion",
            "messages": [
                {"role": "user", "content": "오늘 너무 우울해"},
                {"role": "assistant", "content": "오늘 무슨 일이 있었어? 괜찮다면 이야기해 줘. 들어줄게."}
            ]
        },
        {
            "category": "gaming",
            "messages": [
                {"role": "user", "content": "오늘 게임에서 졌어"},
                {"role": "assistant", "content": "아 아쉽겠다. 어떤 게임 했는데?"},
                {"role": "user", "content": "롤"},
                {"role": "assistant", "content": "롤이었구나 ㅋㅋ 어떤 라인 했어?"}
            ]
        }
    ]
}
