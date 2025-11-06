import pickle
import numpy as np
import gradio as gr

# load model
model = pickle.load(open("model.pkl","rb"))
scaler = pickle.load(open("scaler.pkl","rb"))

# only 9 features (NO DTC)
FEATURES = ["SOC","Charging_Cycles","Battery_Temp","Motor_RPM","Motor_Torque",
            "Motor_Temp","Brake_Pad_Wear","Charging_Voltage","Tire_Pressure"]

def predict_soh(SOC,Charging_Cycles,Battery_Temp,Motor_RPM,Motor_Torque,Motor_Temp,Brake_Pad_Wear,Charging_Voltage,Tire_Pressure):
    arr = np.array([[SOC,Charging_Cycles,Battery_Temp,Motor_RPM,Motor_Torque,Motor_Temp,Brake_Pad_Wear,Charging_Voltage,Tire_Pressure]])
    arr = scaler.transform(arr)
    pred = model.predict(arr)[0]
    return float(pred)

inputs_ui = [gr.Number(label=f) for f in FEATURES]
output_ui = gr.Number(label="Predicted SOH")

demo = gr.Interface(fn=predict_soh, inputs=inputs_ui, outputs=output_ui, 
                    title="Battery State Of Health Prediction")

if __name__ == "__main__":
    demo.launch()
