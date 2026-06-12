# 🎙️ Personal Voice Assistant (Windows Native Edition)

A lightweight, high-performance personal voice assistant designed to process user input, map requests to specific action paths via structured rule-matching, and respond with real-time text-to-speech output. 

Unlike traditional Python voice engines that face heavy compilation bottlenecks on newer environments (like Python 3.14+), this architecture targets the **native Windows SAPI subsystem** directly. This keeps the project highly responsive and completely dependency-free for audio output.

---

## ✨ Features

* 🔊 **Zero-Dependency TTS:** Executes fast audio rendering using the native Windows Speech API (`System.Speech`).

* ⚡ **Structured Rule Engine:** Instant keyword mapping for tasks like system time retrieval and automatic web execution.

* 🛡️ **Modern Environment Stability:** Fully optimized to run on the latest Python installations without crashing on missing C++ build wheels.

* 📂 **Subprocess Isolation:** Speech synthesis executes inside isolated terminal instances, preventing main-loop execution blocking.

---

## 🚀 Getting Started

### Prerequisites

* **Operating System:** Windows 10 or 11
* **Python Version:** Python 3.10 to Python 3.14+

### Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/personal-voice-assistant.git](https://github.com/YOUR_USERNAME/personal-voice-assistant.git)
   cd personal-voice-assistant
