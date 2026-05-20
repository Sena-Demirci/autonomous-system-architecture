# Autonomous Vehicle Architecture 

> ⚠️ **NOTE**
>
> This project is **NOT** designed to be run directly.
> It has been **intentionally left incomplete**.
>
> It is a **software architecture** architecture project.
>Some sections have been deliberately omitted.
> This project focuses on system design, control logic, and architecture.

---
## Documentation

- [Architecture Document](docs/architecture.pdf)
- [System Diagram](docs/diagram.pdf)
## Architecture

Detailed system design is available below:

- [View Architecture PDF](docs/architecture.pdf)


##  Overview

This repository shows a modular system design for autonomous vehicles. 
It focuses on how complex systems can be organized, expanded, and maintained over time.


This project does not give a ready-to-run solution. Instead, it shows:

- how components interact  
- how decisions are made  
- how stability and control are achieved  

---

## System Architecture

Sensor → Control → Mission → Output

### - Sensor Layer
It takes data from hardware and turns it into organized system data.

### - Control Layer
Implements PID-based stabilization for:

- Roll  
- Pitch  
- Yaw  

### - Mission Layer
Uses a Finite State Machine (FSM) to control behavior:

- INIT  
- SEARCH  
- TRACK  

### - Motor Mixer
It changes control outputs into motor commands.

### - Telemetry
It shows the system state for monitoring and debugging.

### - Watchdog
It detects when the system freezes and keeps it safe.

---

## !! Important

This is an architectural framework.

It is **NOT**:

- a finished autonomous system  
- directly usable  
- hardware-integrated  

---

##  Use of AI

AI tools were used during development to help with learning.

The system architecture, modular design, and integration logic show my own understanding of autonomous systems and software design principles.

AI was used to help learning, not to replace the design process.

---

##  Run 

```bash
python main.py
