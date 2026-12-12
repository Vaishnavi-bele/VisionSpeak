# VisionSpeak

### An AI-powered interactive learning companion for children

VisionSpeak is an educational computer vision project designed to help children explore everyday objects through a camera-based interactive learning experience.

The system detects objects, tracks them across frames, interprets their positions, and retrieves educational explanations from a local knowledge base.

## Features

### Implemented
- Real-time webcam capture
- YOLOv8 object detection
- GPU and CPU inference support
- SORT multi-object tracking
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

Install PyTorch and Torchvision using the official
PyTorch installation selector.

Install the remaining dependencies:

```bash
pip install -r requirements.txt
```

Download the YOLOv8n weights and place `yolov8n.pt`
in the project root.

## Run

```bash
python run.py
```

## Run Tests

```bash
python tests/test_camera.py
python tests/test_event_manager.py
python tests/test_knowledge_base.py
python tests/test_scene_stability.py
```

## Hardware

GPU acceleration is supported with a compatible
NVIDIA GPU, driver and PyTorch CUDA installation.
CPU inference is also supported.

## Project Status

VisionSpeak is actively under development.
The computer vision and educational explanation
pipeline is implemented. Voice and interactive
learning capabilities are planned.

## License

License to be determined.
