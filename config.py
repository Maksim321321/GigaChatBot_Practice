MODES = {
    "short": {
        "temperature": 0.3,
        "max_tokens": 150,
        "system_prompt": "Отвечай кратко, по существу, без лишних деталей."
    },

    "long": {
        "temperature": 0.5,
        "max_tokens": 1500,
        "system_prompt": "Отвечай подробно, объясняй причины, приводи примеры."
    },

    "creative": {
        "temperature": 1.3,
        "max_tokens": 1000,
        "system_prompt": "Отвечай креативно, предлагай необычные идеи и решения."
    }
}