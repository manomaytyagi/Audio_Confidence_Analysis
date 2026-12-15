"""Entry point for the speech confidence analyzer Gradio application."""
import sys
from pathlib import Path

import gradio as gr
import uuid

# Make the project-level package available when this script is run directly.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.speech_confidence.data.database import initialize_database, add_participant, get_participants, get_participant
from tabs.calibration import build_calibration_section
from src.speech_confidence.audio.recording import save_calibration_recordings


def show_data_collection():
    return gr.Column(visible=True)

def show_calibration():
    return gr.Column(visible=True)

def register_participant():
    participant_id = uuid.uuid4().hex
    participant_id = "P-" + participant_id
    add_participant(participant_id)
    return participant_id, f"Participant ID: {participant_id}", gr.Column(visible=True)

def save_calibration(participant_id: str, reading_path: str, natural_path: str):
    if(participant_id is None or participant_id == ""):
        raise ValueError("Participant ID is not set.")
    if reading_path is None or reading_path == "":
        raise ValueError("Reading audio file path is not set.")
    if natural_path is None or natural_path == "":
        raise ValueError("Natural speech audio file path is not set.")
    
    if not get_participant(participant_id):
        raise ValueError("Participant ID does not exist in the database.")
    
    saved_recordings = save_calibration_recordings(
        participant_id, reading_path, natural_path
    )
    session_id = saved_recordings["session_id"]
    
    return session_id, f"Calibration recordings saved for participant {participant_id} in session {session_id}."


with gr.Blocks() as demo:
    gr.Markdown("# Speech Confidence Analyzer")
    gr.Markdown("Please choose either of the options")
    with gr.Row():
        data_collection = gr.Button("Data Collection")
        data_annotation = gr.Button("Evaluate Data")
        data_calibration = gr.Button("Launch Speech Calibration and Analysis")
    
    calibration_section, Task1_audio_raw, Task2_audio_raw, save_calibration_btn = build_calibration_section()    
    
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
    
    data_calibration.click(fn = show_calibration, inputs=[], outputs= calibration_section)
    
    save_calibration_btn.click(fn=save_calibration, inputs=[participant_id_state, Task1_audio_raw, Task2_audio_raw], outputs=[gr.Markdown(), gr.Markdown()])
        
        
demo.launch()