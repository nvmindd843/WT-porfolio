import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Projects | Sachi Aratti</title>
    <link rel="stylesheet" href="css/style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        .project-card { margin-bottom: 4rem; padding: 3rem; background: var(--glass-bg); backdrop-filter: blur(12px); border: 1px solid var(--glass-border); border-radius: 20px; transition: var(--transition); }
        .project-card:hover { border-color: rgba(124, 58, 237, 0.3); box-shadow: 0 10px 40px -10px rgba(124, 58, 237, 0.15); }
        .feature-list { list-style: none; margin-top: 1.5rem; display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
        .feature-list li { display: flex; align-items: start; gap: 0.5rem; color: var(--text-secondary); font-size: 0.95rem; }
        .feature-list li i { color: var(--accent-purple); margin-top: 4px; }
        .tag-container { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 1.5rem; }
        .tag { font-size: 0.75rem; padding: 4px 10px; background: rgba(124, 58, 237, 0.08); color: var(--accent-purple); border-radius: 20px; border: 1px solid rgba(124, 58, 237, 0.15); text-transform: uppercase; letter-spacing: 1px; }
        
        .showcase-header { margin-bottom: 2rem; border-bottom: 1px solid var(--glass-border); padding-bottom: 1rem; }
        .system-overview { background: rgba(124, 58, 237, 0.04); padding: 1.5rem; border-radius: 10px; margin: 1.5rem 0; border-left: 3px solid var(--accent-purple); color: var(--text-primary); }
        .tech-stack ul { list-style-type: none; padding: 0; margin-bottom: 1rem; color: var(--text-secondary); }
        .tech-stack li { margin-bottom: 0.5rem; }
        .tech-stack strong { color: var(--text-primary); }
        
        .code-block { background: #1e293b; padding: 1.5rem; border-radius: 12px; color: #cbd5e1; font-family: monospace; white-space: pre-wrap; overflow-x: auto; margin-top: 1rem; font-size: 0.85rem; border: 1px solid rgba(15, 23, 42, 0.08); }
    </style>
</head>
<body>
    <header>
        <div class="logo">Sachi Aratti</div>
        <nav>
            <ul>
                <li><a href="index.html">Home</a></li>
                <li><a href="about.html">About</a></li>
                <li><a href="skills.html">Skills</a></li>
                <li><a href="learnings.html">Learnings</a></li>
                <li><a href="projects.html">Projects</a></li>
                <li><a href="certificates.html">Certificates</a></li>
                <li><a href="contact.html">Contact</a></li>
            </ul>
        </nav>
    </header>

    <main class="container">
        <div class="animate">
            <h1 class="section-title">Project <span class="text-gradient">Showcase</span></h1>
            <p class="section-subtitle">Deep dives into my academic and software engineering projects, structured semester-wise.</p>
        </div>

        <!-- 1st Semester Project: Pet Service Portal -->
        <div class="project-card animate delay-1">
            <div class="showcase-header">
                <div class="tag-container">
                    <span class="tag">Design Thinking</span>
                    <span class="tag">Social Innovation</span>
                    <span class="tag">Web Technologies</span>
                    <span class="tag">1st Semester</span>
                </div>
                <h2 style="font-size: 2.5rem; margin-bottom: 0.5rem;">Pet Services Portal</h2>
                <h3 style="color: var(--text-secondary); font-weight: 400; font-size: 1.2rem;">Human-Centric Digital Ecosystem for Urban Pet Care</h3>
            </div>
            
            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Overview & Problem Statement</h4>
            <p style="margin-bottom: 1rem; color: var(--text-primary);">
                This project was created for the course <strong>Design Thinking and Social Innovation</strong>. The primary problem statement focused on addressing the multi-dimensional pet ownership challenges faced by individuals in urban areas who lack the time, information, or structured guidance to satisfy their pets' physical, nutritional, and medical needs. Lack of localized resources frequently leads to poor care and higher animal abandonment rates.
            </p>
            <p style="margin-bottom: 1rem; color: var(--text-secondary);">
                To bridge this gap, we designed and built a web portal providing discovery, comparison, and direct booking options for local pet services. It compiles and details nearby vet clinics, pet stores, grooming centers, and daycare facilities.
            </p>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Technical Implementation</h4>
            <div class="system-overview">
                <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>Frontend Engineering & Spatial Querying:</strong></p>
                <p style="color: var(--text-secondary); font-size: 0.95rem;">
                    The client-side interface is developed using semantic HTML5, modern layout techniques (CSS Grid & Flexbox), and Vanilla JS (ES6+). It utilizes the <strong>Leaflet.js mapping API</strong> to geolocate users and calculate straight-line distances to nearby pet service listings retrieved from a mock datastore. Users can apply filters based on service type, operational hours, rating thresholds, and distance radius. Booking workflows handle appointment details and store them persistently in the browser's <code>localStorage</code>, allowing fully functional scheduling simulations without backend overhead.
                </p>
            </div>
            
            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Tech Stack</h4>
            <div class="tech-stack" style="margin-bottom: 1.5rem;">
                <ul>
                    <li><strong>Frontend:</strong> HTML5, CSS3, Vanilla JavaScript (ES6+), FontAwesome Icons.</li>
                    <li><strong>APIs & Libraries:</strong> Leaflet.js (for OpenStreetMap rendering and marker management).</li>
                    <li><strong>Data Storage:</strong> Browser LocalStorage (JSON-serialized appointment scheduling).</li>
                </ul>
            </div>
        </div>

        <!-- 2nd Semester Project 1: Mouse Master -->
        <div class="project-card animate delay-1">
            <div class="showcase-header">
                <div class="tag-container">
                    <span class="tag">Engineering Exploration</span>
                    <span class="tag">Hardware & Kinematics</span>
                    <span class="tag">PWM Actuation</span>
                    <span class="tag">2nd Semester</span>
                </div>
                <h2 style="font-size: 2.5rem; margin-bottom: 0.5rem;">Mouse Master</h2>
                <h3 style="color: var(--text-secondary); font-weight: 400; font-size: 1.2rem;">Electro-Mechanical Rig for Physical Mouse Control</h3>
            </div>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Overview & Project Mandate</h4>
            <p style="margin-bottom: 1rem; color: var(--text-primary);">
                Developed for the **Engineering Exploration** course during the 2nd semester, the objective was to design a physical, electro-mechanical hardware system capable of physically operating a standard mechanical/optical computer mouse (moving, clicking, and scrolling) without modifying the mouse's internal circuitry.
            </p>
            <p style="margin-bottom: 1rem; color: var(--text-secondary);">
                Rather than using software APIs to simulate mouse movements, the team built a hardware coordinate table that moves the physical mouse body across a flat pad and manipulates the physical buttons and scroll wheel using direct mechanical linkages.
            </p>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Technical & Kinematic Execution</h4>
            <div class="system-overview">
                <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>Servo Motor Arrangement & Pulley Kinematics:</strong></p>
                <p style="color: var(--text-secondary); font-size: 0.95rem;">
                    The system features high-torque servo motors positioned symmetrically along the perimeter of a circular mounting base. These servo motors drive a miniature pulley and tension-cable suspension rig connected to a central sliding carriage holding the optical mouse. By coordinating the rotational angle of each servo via PWM (Pulse Width Modulation) duty-cycle adjustments, the carriage can translate smoothly in X and Y directions. 
                    <br><br>
                    To execute clicks and scrolls, independent micro-servos are mounted directly on the sliding carriage. When a click instruction is received, the corresponding micro-servo rotates a small physical cam downwards, depressing the left or right mouse button. Scroll movements are achieved by a micro-servo geared directly to the outer surface of the optical mouse's physical scroll wheel. Commands are parsed and processed on a microcontroller received over serial (USB/UART) communication.
                </p>
            </div>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Hardware Components</h4>
            <div class="tech-stack" style="margin-bottom: 1.5rem;">
                <ul>
                    <li><strong>Actuators:</strong> High-torque MG996R Servo Motors (X-Y pulley movement), SG90 Micro-Servos (clicking and scrolling wheel actuation).</li>
                    <li><strong>Control Platform:</strong> Arduino Uno / microcontroller (managing PWM pulse frequencies).</li>
                    <li><strong>Communication Protocols:</strong> Serial UART over USB link, processing remote control coordinate packets.</li>
                </ul>
            </div>
        </div>

        <!-- 2nd Semester Project 2: Online Exam Proctoring Algorithm Analyzer -->
        <div class="project-card animate delay-2">
            <div class="showcase-header">
                <div class="tag-container">
                    <span class="tag">Design and Analysis of Algorithms</span>
                    <span class="tag">C++ Backend</span>
                    <span class="tag">String Matching</span>
                    <span class="tag">Graph Clustering</span>
                    <span class="tag">2nd Semester</span>
                </div>
                <h2 style="font-size: 2.5rem; margin-bottom: 0.5rem;">Online Exam Proctoring Algorithm Analyzer</h2>
                <h3 style="color: var(--text-secondary); font-weight: 400; font-size: 1.2rem;">Non-ML Algorithmic Detection of Collusion & Cheating Patterns</h3>
            </div>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Overview & Objective</h4>
            <p style="margin-bottom: 1rem; color: var(--text-primary);">
                Developed for the **Design and Analysis of Algorithms (DAA)** course, this system analyzes exam response papers post-submission to identify collusion or cooperative cheating networks. Unlike traditional proctoring systems that rely on resource-heavy machine learning models, this software uses pure, highly optimized classical algorithms to analyze similarity in response patterns.
            </p>
            <p style="margin-bottom: 1rem; color: var(--text-secondary);">
                When students upload their answer sheets, the backend performs comparative string and structural similarity analysis on text blocks, sequences of multiple-choice selections, and shared incorrect patterns, mapping out networks of collusion.
            </p>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Algorithmic Architecture & Data Structures</h4>
            <div class="system-overview">
                <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>String Matching & Graph Clique Finding Pipelines:</strong></p>
                <p style="color: var(--text-secondary); font-size: 0.95rem;">
                    1. **String Similarity Analysis:** Student textual answers are compared pair-wise using the **Rabin-Karp string-matching algorithm** (hashing substrings to detect matching blocks) and the **Knuth-Morris-Pratt (KMP) search algorithm** to scan for repeated phrasing sequences and identical incorrect answers. Substring matches are normalized to generate a similarity score between 0.0 and 1.0.
                    <br><br>
                    2. **Graph-Based Clustering:** The pairwise similarity metrics are modeled as an undirected weighted graph where each vertex represents a student, and weighted edges represent similarity scores. If an edge weight exceeds a critical threshold, it is logged. The backend utilizes **Disjoint Set Union (DSU)** and **Connected Components (via DFS/BFS)** to identify clusters of mutually similar answer sheets (representing potential cheating cliques).
                    <br><br>
                    3. **Web Visualization Dashboard:** The frontend maps out these clusters using a dynamic **Similarity Heatmap** and node-link graph visualizations, identifying high-risk students and plotting their computed **Cheating Likelihood Index (CLI)**.
                </p>
            </div>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Technical Stack</h4>
            <div class="tech-stack" style="margin-bottom: 1.5rem;">
                <ul>
                    <li><strong>Computation Backend:</strong> C++ (Object-Oriented structure optimized for speed and complex graph traversals).</li>
                    <li><strong>Frontend & Dashboard:</strong> HTML5, CSS3, JavaScript (D3.js / SVG for interactive graph rendering).</li>
                    <li><strong>Core Algorithms:</strong> Rabin-Karp substring hashing, Knuth-Morris-Pratt (KMP) linear search, Disjoint Set Union (DSU) path compression, Depth-First Search (DFS) for connected components.</li>
                </ul>
            </div>
        </div>

        <!-- 3rd Semester Project: Motorcycle Black Box -->
        <div class="project-card animate delay-2" id="smart-guardian">
            <div class="showcase-header">
                <div class="tag-container">
                    <span class="tag">Internet of Things</span>
                    <span class="tag">Edge AI / YOLOv8</span>
                    <span class="tag">Telematic Systems</span>
                    <span class="tag">3rd Semester</span>
                </div>
                <h2 style="font-size: 2.5rem; margin-bottom: 0.5rem;">Smart Guardian</h2>
                <h3 style="color: var(--text-secondary); font-weight: 400; font-size: 1.2rem;">Distributed IoT Motorcycle Black-Box & Active Safety (ADAS)</h3>
            </div>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Overview & Problem Statement</h4>
            <p style="margin-bottom: 1rem; color: var(--text-primary);">
                Developed for the **Internet of Things (IoT)** course during the 3rd semester, the project aims to decrease the high mortality rates in two-wheeler crashes. It does this by combining active safety alerts (ADAS) with an immutable logging mechanism (Black-Box) to preserve telemetry and camera recordings for post-incident investigation.
            </p>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Distributed Architecture & Data Engineering</h4>
            <div class="system-overview">
                <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>Edge-Fog-Cloud Coordination:</strong></p>
                <p style="color: var(--text-secondary); font-size: 0.95rem;">
                    1. **Edge Processing (Active Safety):** An onboard microprocessor integrates a **Pixhawk IMU sensor** and a rear-facing camera. Real-time video feeds are processed by a quantized **YOLOv8 object detection model** deployed on an edge AI accelerator (e.g. Raspberry Pi paired with a Coral TPU) to detect tailgating vehicles, calculating threat levels and triggering haptic/LED warnings.
                    <br><br>
                    2. **Inertial Analysis & Event Buffer:** The Pixhawk IMU is monitored continuously at 100Hz. If acceleration or lean angle limits are breached (representing a crash event), the system locks a C++ **Circular RAM Ring Buffer** containing the previous 30 seconds of video and sensor logs, writing it immediately to non-volatile SD storage.
                    <br><br>
                    3. **Cloud Synchronization:** When internet connectivity is established, telemetry packets (GPS coords, velocity vectors, IMU graphs) and encrypted crash video files are pushed to a central database via **MQTT protocols**, populating a web dashboard.
                </p>
            </div>

            <h4 style="color: var(--accent-cyan); margin-bottom: 1rem; font-size: 1.2rem;">Key Features</h4>
            <ul class="feature-list">
                <li>
                    <i class="fa-solid fa-eye"></i>
                    <div>
                        <strong>YOLOv8 Threat Detection:</strong>
                        <span style="display: block; font-size: 0.85rem; color: var(--text-secondary);">Quantized object detection running at 25+ FPS on edge hardware to calculate relative distance.</span>
                    </div>
                </li>
                <li>
                    <i class="fa-solid fa-car-burst"></i>
                    <div>
                        <strong>Threshold Crash Detection:</strong>
                        <span style="display: block; font-size: 0.85rem; color: var(--text-secondary);">Real-time IMU filter detecting impact shocks and high-velocity angular roll.</span>
                    </div>
                </li>
                <li>
                    <i class="fa-solid fa-rotate"></i>
                    <div>
                        <strong>Circular Memory Buffer:</strong>
                        <span style="display: block; font-size: 0.85rem; color: var(--text-secondary);">Optimized circular RAM buffer written in C++ that prevents SD card wear and saves incident footage.</span>
                    </div>
                </li>
                <li>
                    <i class="fa-solid fa-cloud-arrow-up"></i>
                    <div>
                        <strong>IoT MQTT Uploads:</strong>
                        <span style="display: block; font-size: 0.85rem; color: var(--text-secondary);">Automated data transmission to a central web platform for post-crash forensic reconstruction.</span>
                    </div>
                </li>
            </ul>
        </div>

        <!-- 4th Semester Project: Vaani.AI -->
        <div class="project-card animate delay-3" id="vaani-ai">
            <div class="showcase-header">
                <div class="tag-container">
                    <span class="tag">Software Engineering</span>
                    <span class="tag">Web Technology</span>
                    <span class="tag">NLP & LLM API</span>
                    <span class="tag">4th Semester</span>
                </div>
                <h2 style="font-size: 2.5rem; margin-bottom: 0.5rem;">Vaani AI</h2>
                <h3 style="color: var(--text-secondary); font-weight: 400; font-size: 1.2rem;">Audio-to-Structured-JSON Medical Portal & Zero-Hallucination Query Engine</h3>
            </div>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.2rem;">Overview & Course Background</h4>
            <p style="color: var(--text-secondary); margin-bottom: 1.5rem;">
                Developed for the **Software Engineering and Web Technology** course in the 4th Semester, **Vaani AI** is an intelligent medical web platform. It digitizes doctor-patient audio consultations in real-time, extracts structured medical details, and allows secure, context-restricted querying of historic records without any AI hallucinations.
            </p>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.5rem;">1. Project Overview</h4>
            <p style="margin-bottom: 1.5rem; color: var(--text-secondary);">
                The application coordinates a dual-engine architecture: a primary Node.js server handling low-latency media storage, authentication, and SQL operations, and a secondary FastAPI server processing NLP entity tags and semantic index routing. Voice consultations are transcribed, converted into structured medical JSON format, and securely stored.
            </p>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.5rem;">2. Technology Stack</h4>
            <div class="tech-stack" style="margin-bottom: 1.5rem;">
                <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>Frontend Technologies:</strong></p>
                <ul>
                    <li>Responsive UI constructed with HTML5, CSS3, and Vanilla JavaScript. Real-time client-side audio capture utilizes the **WebRTC / MediaRecorder API** to buffer audio streams.</li>
                </ul>

                <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>Primary Backend (Node.js):</strong></p>
                <ul>
                    <li>Express.js API routing, <code>mysql2/promise</code> for asynchronous relational operations, JWT cookies for role authentication (Doctor vs Patient), and memory-buffered processing (using <code>multer.memoryStorage()</code>) to parse audio data entirely in RAM.</li>
                </ul>

                <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>Cloud AI Integrations:</strong></p>
                <ul>
                    <li>**Speech-to-Text:** Sarvam AI's <code>saaras:v3</code> model optimized for Indic-English linguistic variations.</li>
                    <li>**Data Structuring:** Google Gemini 2.5 Flash to automatically extract symptoms, diagnoses, prescriptions, and follow-ups into a schema-conforming JSON payload.</li>
                    <li>**Hallucination-Free Query Engine:** Groq API running <code>llama-3.1-8b-instant</code> with a low temperature setting (0.1) and strict context anchoring to limit answers to database facts.</li>
                </ul>
            </div>

            <h4 style="color: var(--accent-cyan); margin-bottom: 0.5rem; font-size: 1.5rem;">3. System Workflows</h4>
            
            <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>A. Voice Consultation Pipeline</strong></p>
            <div class="code-block" style="margin-bottom: 1.5rem;">
sequenceDiagram
    participant Doctor
    participant Frontend
    participant NodeServer
    participant SarvamAI
    participant GeminiAI
    participant MySQL

    Doctor->>Frontend: Clicks "Start Recording" & speaks
    Frontend->>Frontend: Captures audio via MediaRecorder (WebM)
    Doctor->>Frontend: Clicks "Stop" -> Submits form
    Frontend->>NodeServer: POST /api/transcribe (Audio Blob + Patient Phone)
    NodeServer->>SarvamAI: Forwards audio for ASR
    SarvamAI-->>NodeServer: Returns raw text transcript
    NodeServer->>GeminiAI: Sends transcript with strict JSON prompt
    GeminiAI-->>NodeServer: Returns structured medical JSON
    NodeServer->>MySQL: Inserts transcript & JSON into conversation_summary
    MySQL-->>NodeServer: Success confirmation
    NodeServer-->>Frontend: Displays transcription & structured data to Doctor
            </div>

            <p style="color: var(--text-primary); margin-bottom: 0.5rem;"><strong>B. Intelligent Chatbot Retrieval</strong></p>
            <div class="code-block" style="margin-bottom: 1.5rem;">
sequenceDiagram
    participant User
    participant Frontend
    participant NodeServer
    participant MySQL
    participant GroqAI

    User->>Frontend: Types medical query in Chat Widget
    Frontend->>NodeServer: POST /api/chat (Query + JWT Token)
    NodeServer->>NodeServer: Decodes JWT to determine role (Doctor/Patient)
    NodeServer->>MySQL: Fetch last 50 records by Email (Doctor) or Phone (Patient)
    MySQL-->>NodeServer: Returns historical context & structured JSON
    NodeServer->>GroqAI: Injects query + context + STRICT Prompt (Temp: 0.1)
    GroqAI-->>NodeServer: Returns factual, contextual response
    NodeServer-->>Frontend: Renders Markdown response to user
            </div>
        </div>

    </main>

    <footer>
        <p>&copy; 2026 Sachi Aratti. Designed with precision and passion.</p>
    </footer>

    <script src="js/script.js"></script>
</body>
</html>"""

with open("c:\\\\Users\\\\HP\\\\.gemini\\\\antigravity-ide\\\\scratch\\\\portfolio\\\\projects.html", "w", encoding="utf-8") as f:
    f.write(html_content)
print("Updated successfully.")
