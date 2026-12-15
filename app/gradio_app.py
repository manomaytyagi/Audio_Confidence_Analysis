"""Entry point for the speech confidence analyzer Gradio application."""
import sys
from pathlib import Path

import gradio as gr
import uuid

# Make the project-level package available when this script is run directly.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.speech_confidence.data.database import initialize_database, add_participant, get_participants, get_participant
from tabs.calibration import build_calibration_section

def show_data_collection():
    return gr.Column(visible=True)

def register_participant():
    participant_id = uuid.uuid4().hex
    participant_id = "P-" + participant_id
    add_participant(participant_id)
    return participant_id, f"Participant ID: {participant_id}", gr.Column(visible=True)


with gr.Blocks() as demo:
    gr.Markdown("# Speech Confidence Analyzer")
    gr.Markdown("Please choose either of the options")
    with gr.Row():
        data_collection = gr.Button("Data Collection")
        data_annotation = gr.Button("Evaluate Data")
        data_calibration = gr.Button("Launch Speech Calibration and Analysis")
    
    calibration_section, Task1_audio_raw, Task2_audio_raw = build_calibration_section()    
    
    with gr.Column(visible=False) as data_collection_section: 
        gr.Markdown("Participant Registration")
        gr.Markdown("The Process contains 3 steps :- ")
        gr.Markdown(" 1. Recite a 100 word paragraph")
        gr.Markdown("2. Describe a recent project or learning with a technical approach")
        gr.Markdown("3. Answer some questions and rate your confidence for each on a scale of 1-5")
        
        start_collection = gr.Button("Start")
        participant_id_state = gr.State(value=None)
        participant_id_user = gr.Markdown()
        
    data_collection.click(fn = show_data_collection, inputs=[], outputs = data_collection_section)
    start_collection.click(fn=register_participant, inputs=[], outputs=[participant_id_state, participant_id_user, calibration_section])
    
    data_calibration.click(fn = register_participant, inputs=[], outputs= [participant_id_state, participant_id_user, calibration_section])
        
        
demo.launch()