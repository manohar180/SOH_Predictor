🔋 Battery State of Health Prediction (EV Battery)

This project predicts the State of Health (SOH) of an Electric Vehicle battery using Machine Learning.
User enters real time battery & motor sensor parameters → model predicts SOH instantly.

🚗 Main Goal

To help understand battery degradation early so that maintenance can be planned before failure.

⚡ Tech Stack
Type	Used
ML Model	Decision Tree Regressor
Scaling	StandardScaler
Language	Python
UI	Gradio
Deployment	HuggingFace
Libraries	sklearn, numpy, pickle
📁 Project Structure
├── model.pkl
├── scaler.pkl
├── app.py
├── requirements.txt
└── README.md

📡 Live Demo Link
👉 [<copy this link and paste in your browser to see live demo>](https://huggingface.co/spaces/manohar18/SOH-Predictor)


🔢 Input Features Used
Feature
SOC
Charging Cycles
Battery Temp
Motor RPM
Motor Torque
Motor Temp
Brake Pad Wear
Charging Voltage
Tire Pressure

✨ Output

Predicted SOH (float)

⭐ Future Improvements

try ensemble models
add live vehicle CAN stream integration
try feature selection + SHAP importance
