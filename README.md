# ARTEM FOX | TACTICAL DOSSIER

A highly stylized, immersive personal portfolio website inspired by the tactical HUD interfaces of the *Ace Combat* series (specifically Sol Squadron / Erusean Air & Space Administration).

![Version](https://img.shields.io/badge/version-1.0.0-orange)
![Framework](https://img.shields.io/badge/Framework-Flask--3.0.3-red)
![Style](https://img.shields.io/badge/Aesthetic-Tactical--HUD-orange)

## 🛠 Features

- **Tactical Intro Overlay**: A restricted access landing page that requires user authorization to decrypt and enter the dossier.
- **Interactive Asset Schematic**: Features an Su-34 "Platypus" that performs a high-altitude jump and 360° flip with a "Yippie!" sound effect when engaged.
- **Dynamic HUD Interface**:
    - Scanline and CRT flickering effects.
    - Geometric "clip-path" containers.
    - Responsive grid for technical and operational evaluations.
- **Secure Uplinks**: 
    - Animated GitHub connection links.
    - Interactive Gmail uplink that reveals the pilot's contact address upon activation.
- **Sol Squadron Lore**: Integrated quotes and branding from the Ace Combat universe.

## 🚀 Installation & Setup

### Prerequisites
- Python 3.10 or higher
- Pip (Python package manager)

### Local Deployment
1. **Clone the Repository**
   ```bash
   git clone https://github.com/PolarFox01/Project1-gemini.git
   cd Project1-gemini
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the Server**
   ```bash
   python app.py
   ```

4. **Access the Interface**
   Open your browser and navigate to:
   `http://127.0.0.1:5000`

## 📁 Project Structure
- `app.py`: The Flask backend serving the data.
- `templates/index.html`: The core HUD structure and Jinja2 templates.
- `static/style.css`: All tactical styling, animations, and HUD effects.
- `static/script.js`: Audio management, interaction logic, and intro handling.
- `static/su34.png`: The tactical asset image.
- `static/yippee.mp3`: Interaction audio feedback.

## 📝 License
This project is built for educational and portfolio purposes. Sol Squadron and Ace Combat references are properties of Bandai Namco Entertainment.

---
**ERUSEAN AIR AND SPACE ADMINISTRATION // SOL SQUADRON**  
*SYSTEM: INITIALIZED*
