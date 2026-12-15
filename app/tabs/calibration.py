"""Calibration tab."""

import gradio as gr


def build_calibration_section():
    
    with gr.Column(visible=False) as calibration_section:
        
        gr.Markdown("# Task 1: Standardised Reading")
        gr.Markdown("Good communication begins with careful listening and a clear explanation of ideas. When people work together, they often bring different experiences, questions, and ways of solving problems. A useful project usually starts with a simple goal, followed by a plan that can be tested and improved. During the process, unexpected challenges may appear, so it helps to stay patient, explain decisions, and consider other viewpoints. Small details matter too: accurate notes, thoughtful questions, and regular feedback can prevent confusion. By reviewing what worked and what did not, a team can learn from each attempt and make its next effort stronger.")
        Task1_audio_raw = gr.Audio(
            sources=["microphone"],
            type="filepath",
            format="wav"
        )
        gr.Markdown("# Task 2: Spontaneous Speech")
        gr.Markdown("Describe a recent project explaining its technical aspects in about 60 seconds.")
        Task2_audio_raw = gr.Audio(
            sources=["microphone"],
            type="filepath",
            format="wav"
        )
        
        save_calibration_btn = gr.Button("SAVE")
        

    return calibration_section, Task1_audio_raw, Task2_audio_raw, save_calibration_btn
    