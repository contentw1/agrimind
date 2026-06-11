#!/usr/bin/env python3
from agrimind.sky_layer import VisionSensor, SoilSensor, EnvironmentSensor


def main():
    print("Calibrating sensors...")
    
    vision = VisionSensor()
    soil = SoilSensor()
    env = EnvironmentSensor()
    
    vision.activate()
    soil.activate()
    env.activate()
    
    print("Capturing calibration data...")
    vision_data = vision.capture()
    soil_data = soil.read_all()
    env_data = env.read()
    
    print("Calibration complete!")
    print(f"Vision data timestamp: {vision_data.timestamp}")
    print(f"Soil channels: {len(soil_data)}")
    print(f"Env temp: {env_data.air_temperature:.2f}°C")
    
    vision.deactivate()
    soil.deactivate()
    env.deactivate()


if __name__ == "__main__":
    main()
