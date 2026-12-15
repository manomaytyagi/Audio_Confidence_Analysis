"""Audio collection tab."""

import gradio as gr

INTERVIEW_QUESTIONS = [
    {
        "question_id": "Q01",
        "title": "🌟 Something I Could Talk About Forever",
        "category": "enthusiastic",
        "question": "What's something you absolutely love talking about? It could be a movie, a sport, a hobby, a game, a person, or literally anything. Tell me why you're so into it.",
        "duration": 60
    },
    {
        "question_id": "Q02",
        "title": "😂 Story Time!",
        "category": "narrative",
        "question": "Tell me about a funny, embarrassing, unexpected, or memorable moment from your life. Take me through what happened!",
        "duration": 60
    },
    {
        "question_id": "Q03",
        "title": "🎓 Teach Me Something Cool",
        "category": "explanatory",
        "question": "Tell me something interesting that you know and most people might not. It could be a life hack, a weird fact, a magic trick, a hobby, or anything else. Imagine I'm hearing about it for the first time!",
        "duration": 60
    },
    {
        "question_id": "Q04",
        "title": "🔥 Convince Me!",
        "category": "persuasive",
        "question": "Pick any harmless opinion you strongly believe in and try to convince me. Maybe pineapple belongs on pizza, mornings are better than nights, or one particular movie is criminally underrated. Make your case!",
        "duration": 60
    },
    {
        "question_id": "Q05",
        "title": "🚀 What If...?",
        "category": "imaginative",
        "question": "Imagine you wake up tomorrow and suddenly have a completely unexpected superpower. What would it be? What would you do with it? And how would your life change? Let your imagination run wild!",
        "duration": 60
    }
]



