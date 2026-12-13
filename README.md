# VisionSpeak 👁️

### An AI-powered interactive learning companion for children

VisionSpeak is an educational computer vision project designed to help children explore everyday objects through a camera-based interactive learning experience.

The system detects objects, tracks them across frames, interprets their positions, and retrieves educational explanations from a local knowledge base.

## Features

### Implemented
- Real-time webcam capture
- YOLOv8 object detection
- GPU and CPU inference support
- SORT-based multi-object tracking
- Scene understanding and spatial positioning
- Short-term object memory
- Local educational knowledge base
- New-object event detection
- Child-friendly object explanations

### In Development
- Text-to-speech
- Voice interaction
- Interactive quizzes
- Vision-language model integration
- Improved object identity tracking

## How It Works

```text
Webcam Input
     |
     v
YOLOv8 Object Detection
     |
     v
SORT Object Tracking
     |
     v
Scene Interpretation
     |
     v
Object Event Detection
     |
     v
Knowledge Base
     |
     v
Educational Explanations
```

## Technology Stack

- Python
- PyTorch
- YOLOv8
- OpenCV
- NumPy
- SciPy

## Project Structure

```text
VisionSpeak/
├── ai_intelligence/
├── application/
├── datasets/
├── learning_play/
├── models/
├── tests/
├── vision_system/
├── voice_system/
├── benchmarks/
├── run.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Vaishnavi-bele/VisionSpeak.git
cd VisionSpeak
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

Install PyTorch and Torchvision using the official [PyTorch installation selector](https://pytorch.org/get-started/locally/).

Install the remaining dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python run.py
```

The application uses your webcam. Press `Q` or `ESC` to exit.

## Run Tests

Execute the tests from the project root:

```bash
python tests/test_camera.py
python tests/test_event_manager.py
python tests/test_knowledge_base.py
python tests/test_scene_stability.py
```

## Hardware Requirements

- Python 3.10 or newer
- Webcam
- Compatible NVIDIA GPU for CUDA acceleration (optional)
- CPU inference is also supported

## Project Status

VisionSpeak is actively under development.

The computer vision and educational explanation pipeline is implemented. Voice interaction, interactive learning capabilities, and advanced object identity tracking are planned.

## License

License to be determined.
