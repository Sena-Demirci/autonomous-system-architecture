# Autonomous Vehicle Architecture 

> ⚠️ **NOTE**
>
> This project is **NOT** meant to be run directly.
> It is **intentionally left in a non-runnable state**.
>
> It represents a **software architecture**, not a complete system.
>
> Certain components are deliberately incomplete,
> as real-world autonomous systems require hardware integration,
> calibration, and physical testing.
>
> This repository focuses on **system design, control logic, and architecture**.
---
## 📄 Documentation

- [Architecture Document](docs/architecture.pdf)
- [System Diagram](docs/diagram.pdf)
## 📄 Architecture

Detailed system design is available below:

- [View Architecture PDF](docs/architecture.pdf)


##  Overview

This repository presents a modular architecture for autonomous vehicles,
focusing on how complex systems can be structured, scaled, and maintained.

Instead of providing a ready-to-run solution, this project demonstrates:

- how components interact  
- how decisions are made  
- how stability and control are achieved  

---

## ⚙️ System Architecture

Sensor → Control → Mission → Output

### 🔹 Sensor Layer
Abstracts hardware input and provides structured system data.

### 🔹 Control Layer
Implements PID-based stabilization for:

- Roll  
- Pitch  
- Yaw  

### 🔹 Mission Layer
Uses a Finite State Machine (FSM) to control behavior:

- INIT  
- SEARCH  
- TRACK  

### 🔹 Motor Mixer
Transforms control outputs into motor commands.

### 🔹 Telemetry
Reports system state for monitoring and debugging.

### 🔹 Watchdog
Detects system freezes and ensures safety.

---

## ❗ Important

This is an architectural framework.

It is **NOT**:

- ❌ a finished autonomous system  
- ❌ directly usable  
- ❌ hardware-integrated  

---

##  Use of AI

AI tools were used during the development process as a learning aid.

The system architecture, modular design, and integration logic reflect
my own understanding of autonomous systems and software design principles.

AI was used to support exploration, not to replace the design process.

---

##  Run (if you insist)

```bash
python main.py