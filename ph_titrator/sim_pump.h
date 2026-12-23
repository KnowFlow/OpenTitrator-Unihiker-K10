#pragma once

// Integrate the actual on/off edges requested by PumpController, including bursts.
// No GPIO, LEDC or Servo calls. This is an illustrative flow, not a calibration.
class SimPump {
 public:
  void setPeriodHertz(int) {}
  void attach(int, int, int) {}
  void writeMicroseconds(int pulse) {
    integrate();
    rate = 2.0f * (1500 - pulse) / 500.0f;
  }
  bool active() const { return rate > 0; }
  float grams() {
    integrate();
    return mass;
  }

 private:
  uint32_t lastMs = 0;
  float rate = 0;
  float mass = 0;
  void integrate() {
    const uint32_t now = millis();
    mass += rate * (now - lastMs) / 1000.0f;
    lastMs = now;
  }
};
