const API_URL = "http://127.0.0.1:8000";

// ==========================================
// DOM ELEMENTS
// ==========================================

// Camera
const video = document.getElementById("cameraVideo");
const canvas = document.getElementById("detectionCanvas");
const ctx = canvas.getContext("2d");

const placeholder = document.getElementById("cameraPlaceholder");
const startButton = document.getElementById("startCameraBtn");
const stopButton = document.getElementById("stopCameraBtn");
const cameraStatus = document.getElementById("cameraStatus");
const liveIndicator = document.getElementById("liveIndicator");
const detectionCount = document.getElementById("detectionCount");

// Discovery
const discoveryContent = document.getElementById("discoveryContent");
const discoveryHistory = document.getElementById("discoveryHistory");
const historyCount = document.getElementById("historyCount");

// Welcome
const welcomeScreen = document.getElementById("welcomeScreen");
const welcomeStartBtn = document.getElementById("welcomeStartBtn");
const mainContent = document.getElementById("mainContent");

// Welcome audio
const greetingAudio = new Audio();
greetingAudio.preload = "auto";


// ==========================================
// APPLICATION STATE
// ==========================================

let cameraStream = null;
let detectionRunning = false;
let requestInProgress = false;
let animationId = null;
let lastDetectionTime = 0;

const DETECTION_INTERVAL = 400;

const discoveries = new Map();
const missedDetections = new Map();
const MAX_MISSED_DETECTIONS = 3;
const announcedObjects = new Set();

let selectedObject = null;


// ==========================================
// SPEECH STATE
// ==========================================

const speechQueue = [];

let isProcessingSpeech = false;
let currentSpeechAudio = null;
let speechSession = 0;


// ==========================================
// HTML SECURITY
// ==========================================

function escapeHTML(value) {

    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);

}


// ==========================================
// WELCOME SCREEN
// ==========================================

async function startWelcomeExperience() {

    if (welcomeStartBtn.disabled) return;

    welcomeStartBtn.disabled = true;
    welcomeStartBtn.textContent = "Preparing your adventure...";

    try {

        greetingAudio.pause();

        greetingAudio.src = `${API_URL}/api/greeting`;
        greetingAudio.currentTime = 0;

        greetingAudio.onended = () => {
            showDashboard();
        };

        greetingAudio.onerror = () => {

            console.error("[WELCOME] Greeting playback failed.");

            welcomeStartBtn.disabled = false;
            welcomeStartBtn.textContent = "Try greeting again";

        };

        await greetingAudio.play();

        welcomeStartBtn.textContent = "Enjoy the greeting!";

    } catch (error) {

        console.error("[WELCOME ERROR]", error);

        welcomeStartBtn.disabled = false;
        welcomeStartBtn.textContent = "Try greeting again";

        alert(
            "Unable to play the welcome greeting.\n\n" +
            error.message
        );

    }

}


function showDashboard() {

    welcomeScreen.classList.add("hidden");
    mainContent.classList.remove("hidden");

    welcomeStartBtn.disabled = false;
    welcomeStartBtn.textContent = "Let's Explore! →";

}


// ==========================================
// CAMERA INITIALIZATION
// ==========================================

async function startCamera() {

    try {

        if (!navigator.mediaDevices?.getUserMedia) {

            throw new Error(
                "Camera access is unavailable. " +
                "Open this application using localhost or HTTPS."
            );

        }

        startButton.disabled = true;
        startButton.textContent = "Starting camera...";

        // Reset discoveries for a new session.
        stopNarration();

        announcedObjects.clear();
        discoveries.clear();

        selectedObject = null;

        renderHistory();

        cameraStream = await navigator.mediaDevices.getUserMedia({

            audio: false,

            video: {

                facingMode: "environment",

                width: { ideal: 640 },

                height: { ideal: 480 }

            }

        });

        video.srcObject = cameraStream;

        await video.play();

        placeholder.classList.add("hidden");

        cameraStatus.textContent = "Camera active";
        liveIndicator.classList.add("active");

        stopButton.disabled = false;

        startButton.disabled = true;
        startButton.textContent = "Camera running";

        detectionRunning = true;
        lastDetectionTime = 0;

        resizeCanvas();
        sendFrameForDetection();
        detectionLoop();

        console.log("[CAMERA] Camera started.");

    } catch (error) {

        console.error("[CAMERA ERROR]", error);

        alert(
            "Unable to start the camera.\n\n" +
            error.message +
            "\n\nPlease allow camera permission and try again."
        );

        stopCamera();

    }

}


// ==========================================
// STOP CAMERA
// ==========================================

function stopCamera() {

    detectionRunning = false;
    requestInProgress = false;

    if (animationId !== null) {

        cancelAnimationFrame(animationId);
        animationId = null;

    }

    if (cameraStream) {

        cameraStream.getTracks().forEach(track => track.stop());
        cameraStream = null;

    }

    video.srcObject = null;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    placeholder.classList.remove("hidden");

    cameraStatus.textContent = "Camera off";
    liveIndicator.classList.remove("active");

    detectionCount.textContent = "0 objects found";

    startButton.disabled = false;
    startButton.textContent = "▶ Start exploring";

    stopButton.disabled = true;

    stopNarration();

    console.log("[CAMERA] Camera stopped.");

}


// ==========================================
// STOP CURRENT NARRATION
// ==========================================

function stopNarration() {

    // Invalidate previous speech operations.
    speechSession++;

    speechQueue.length = 0;

    if (currentSpeechAudio) {

        const audio = currentSpeechAudio;

        currentSpeechAudio = null;

        audio.pause();
        audio.removeAttribute("src");
        audio.load();

    }

    isProcessingSpeech = false;

}


// ==========================================
// BUILD SHORT EXPLANATION
// ==========================================

function buildExplanation(object) {
    const name = object.name || "object";

    const description =
        object.short_description ||
        object.description ||
        "";

    const firstSentence = description
        .split(/[.!?]/)[0]
        .trim();

    if (firstSentence) {
        return `Look! This is a ${name}. ${firstSentence}.`;
    }

    return `Look! This is a ${name}. Can you find another one?`;
}


// ==========================================
// ADD AUTOMATIC SPEECH TO QUEUE
// ==========================================

function queueSpeech(text, objectKey = null) {

    if (!text || !text.trim()) return;

    if (objectKey && announcedObjects.has(objectKey)) {
        return;
    }

    if (objectKey) {

        announcedObjects.add(objectKey);

        // Keep the latest pending discovery rather than
        // allowing a long queue to build up.
        speechQueue.length = 0;

    }

    speechQueue.push({
        text: text.trim(),
        objectKey
    });

    console.log("[VOICE] Queued:", text);

    processSpeechQueue();

}


// ==========================================
// PROCESS AUTOMATIC SPEECH QUEUE
// ==========================================

async function processSpeechQueue() {

    if (isProcessingSpeech) return;

    isProcessingSpeech = true;

    const sessionAtStart = speechSession;

    try {

        while (
            speechQueue.length > 0 &&
            sessionAtStart === speechSession
        ) {

            const item = speechQueue.shift();

            try {

                await playEdgeSpeech(
                    item.text,
                    sessionAtStart
                );

            } catch (error) {

                console.error("[VOICE ERROR]", error);

                // Permit retry after a failed announcement.
                if (item.objectKey) {
                    announcedObjects.delete(item.objectKey);
                }

            }

        }

    } finally {

        if (sessionAtStart === speechSession) {
            isProcessingSpeech = false;
        }

        if (
            speechQueue.length > 0 &&
            !isProcessingSpeech
        ) {
            processSpeechQueue();
        }

    }

}


// ==========================================
// EDGE TTS STREAMING PLAYBACK
// ==========================================

async function playEdgeSpeech(text, sessionId = speechSession) {
    if (!text || !text.trim()) return;
    if (sessionId !== speechSession) return;

    if (currentSpeechAudio) {
        currentSpeechAudio.pause();
        currentSpeechAudio = null;
    }

    const audio = new Audio();

    currentSpeechAudio = audio;
    audio.preload = "auto";

    audio.src = `${API_URL}/api/speak?text=${encodeURIComponent(text)}`;

    await new Promise((resolve, reject) => {
        let finished = false;

        function finish(error = null) {
            if (finished) return;

            finished = true;

            audio.onended = null;
            audio.onerror = null;
            audio.onpause = null;

            if (currentSpeechAudio === audio) {
                currentSpeechAudio = null;
            }

            if (error) {
                reject(error);
            } else {
                resolve();
            }
        }

        audio.onended = () => finish();

        audio.onerror = () => {
            finish(new Error("Edge TTS playback failed."));
        };

        audio.onpause = () => {
            if (sessionId !== speechSession) {
                finish();
            }
        };

        if (sessionId !== speechSession) {
            finish();
            return;
        }

        audio.play().catch(finish);
    });
}

// ==========================================
// MANUAL READ ALOUD
// ==========================================

async function readDiscoveryAloud(object) {

    try {

        // Stop automatic narration and pending announcements.
        stopNarration();

        const sessionId = speechSession;

        const explanation = buildExplanation(object);

        console.log("[READ ALOUD]", explanation);

        await playEdgeSpeech(
            explanation,
            sessionId
        );

    } catch (error) {

        console.error("[READ ALOUD ERROR]", error);

        alert(
            "Unable to play the explanation.\n\n" +
            error.message
        );

    }

}


// ==========================================
// CANVAS RESIZING
// ==========================================

function resizeCanvas() {

    const rect = canvas.getBoundingClientRect();

    const width = Math.round(rect.width);
    const height = Math.round(rect.height);

    if (canvas.width !== width || canvas.height !== height) {

        canvas.width = width;
        canvas.height = height;

    }

}


// ==========================================
// VIDEO DISPLAY COORDINATES
// ==========================================

function getVideoDisplayBounds() {

    const videoWidth = video.videoWidth;
    const videoHeight = video.videoHeight;

    if (!videoWidth || !videoHeight) return null;

    const scale = Math.min(

        canvas.width / videoWidth,

        canvas.height / videoHeight

    );

    const width = videoWidth * scale;
    const height = videoHeight * scale;

    return {

        scale,

        offsetX: (canvas.width - width) / 2,

        offsetY: (canvas.height - height) / 2

    };

}


// ==========================================
// DRAW YOLO BOUNDING BOXES
// ==========================================

function drawDetections(objects) {

    resizeCanvas();

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    const bounds = getVideoDisplayBounds();

    if (!bounds) return;

    objects.forEach(object => {

        const box = object.box;

        const x = bounds.offsetX + box.x1 * bounds.scale;
        const y = bounds.offsetY + box.y1 * bounds.scale;

        const width = (box.x2 - box.x1) * bounds.scale;
        const height = (box.y2 - box.y1) * bounds.scale;

        ctx.strokeStyle = "#ffad62";
        ctx.lineWidth = 3;

        ctx.strokeRect(x, y, width, height);

        const label = object.short_label || object.name;

        ctx.font = "bold 13px Arial";

        const labelWidth = ctx.measureText(label).width + 16;
        const labelHeight = 27;

        const labelY = Math.max(0, y - labelHeight);

        ctx.fillStyle = "#f28b45";

        ctx.fillRect(x, labelY, labelWidth, labelHeight);

        ctx.fillStyle = "#ffffff";

        ctx.fillText(label, x + 8, labelY + 18);

    });

}


// ==========================================
// DETECTION LOOP
// ==========================================

function detectionLoop() {
    if (!detectionRunning) return;

    const now = performance.now();

    if (
        !requestInProgress &&
        video.readyState >= HTMLMediaElement.HAVE_CURRENT_DATA &&
        video.videoWidth > 0 &&
        video.videoHeight > 0 &&
        now - lastDetectionTime >= DETECTION_INTERVAL
    ) {
        lastDetectionTime = now;
        sendFrameForDetection();
    }

    animationId = requestAnimationFrame(detectionLoop);
}

// ==========================================
// SEND FRAME TO FASTAPI
// ==========================================

async function sendFrameForDetection() {

    if (requestInProgress || !detectionRunning) return;

    requestInProgress = true;

    try {

        const captureCanvas = document.createElement("canvas");

        captureCanvas.width = video.videoWidth;
        captureCanvas.height = video.videoHeight;

        const captureContext = captureCanvas.getContext("2d");

        captureContext.drawImage(

            video,

            0,
            0,

            captureCanvas.width,
            captureCanvas.height

        );

        const imageData = captureCanvas.toDataURL("image/jpeg", 0.7);

        const response = await fetch(`${API_URL}/api/detect`, {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                image: imageData

            })

        });

        if (!response.ok) {

            throw new Error(
                `Detection API returned ${response.status}`
            );

        }

        const result = await response.json();

        if (!detectionRunning) return;

        if (!result.success) {

            throw new Error("Object detection was unsuccessful.");

        }

        const objects = result.objects || [];

        drawDetections(objects);

        detectionCount.textContent =

            `${objects.length} object${objects.length === 1 ? "" : "s"} found`;

        updateDiscoveries(objects);

    } catch (error) {

        console.error("[DETECTION ERROR]", error);

        cameraStatus.textContent = "Connection issue";

    } finally {

        requestInProgress = false;

    }

}


// ==========================================
// UPDATE DISCOVERIES
// ==========================================
function updateDiscoveries(objects) {

    const currentlyDetected = new Set();

    // Update objects detected in the current frame.
    objects.forEach(object => {

        const key = String(object.name).toLowerCase();

        currentlyDetected.add(key);

        // Reset missed detection count.
        missedDetections.delete(key);

        const isNewObject = !discoveries.has(key);

        discoveries.set(key, object);

        if (isNewObject) {

            console.log("[DISCOVERY] New object:", object.name);

            if (!selectedObject) {
                selectedObject = key;
            }

            const explanation = buildExplanation(object);

            queueSpeech(explanation, key);
        }

    });

    // Check objects that are no longer detected.
    for (const key of discoveries.keys()) {

        if (!currentlyDetected.has(key)) {

            const missedCount =
                (missedDetections.get(key) || 0) + 1;

            missedDetections.set(key, missedCount);

            // Remove after three consecutive missed detections.
            if (missedCount >= MAX_MISSED_DETECTIONS) {

                console.log("[DISCOVERY] Object removed:", key);

                discoveries.delete(key);
                missedDetections.delete(key);

                if (selectedObject === key) {
                    selectedObject = null;
                }

            }

        }

    }

    // Select another object if the current one disappeared.
    if (!selectedObject && discoveries.size > 0) {
        selectedObject = discoveries.keys().next().value;
    }

    renderHistory();

    if (selectedObject) {
        renderDiscovery(selectedObject);
    } else {
        discoveryContent.innerHTML =
            '<p class="history-empty">Explore your surroundings to discover objects!</p>';
    }

}

// ==========================================
// RENDER DISCOVERY HISTORY
// ==========================================

function renderHistory() {

    const items = Array.from(discoveries.entries());

    historyCount.textContent = items.length;

    if (items.length === 0) {

        discoveryHistory.innerHTML =
            '<p class="history-empty">Your journey starts here.</p>';

        return;

    }

    discoveryHistory.innerHTML = items.map(([key, object]) => `

        <button
            class="history-item ${selectedObject === key ? "selected" : ""}"
            data-key="${escapeHTML(key)}"
            type="button">

            <span class="history-icon">✦</span>

            <span class="history-name">
                ${escapeHTML(object.name)}
            </span>

            <span class="history-arrow">›</span>

        </button>

    `).join("");

    discoveryHistory.querySelectorAll(".history-item").forEach(button => {

        button.addEventListener("click", () => {

            const key = button.dataset.key;

            selectedObject = key;

            renderHistory();

            renderDiscovery(key);

        });

    });

}


// ==========================================
// RENDER EDUCATIONAL DISCOVERY
// ==========================================

function renderDiscovery(key) {

    const object = discoveries.get(key);

    if (!object) return;

    selectedObject = key;

    discoveryContent.innerHTML = `

        <article class="discovery-card">

            <div class="object-category">

                ${escapeHTML(object.category || "Discovery")}

            </div>

            <h3 class="object-title">

                ${escapeHTML(object.name)}

            </h3>

            <div class="confidence-text">

                Detection confidence:

                ${Math.round((object.confidence || 0) * 100)}%

            </div>

            <div class="learning-block">

                <h4>📖 What is it?</h4>

                <p>
                    ${escapeHTML(object.description || "No description available.")}
                </p>

            </div>

            <div class="learning-block">

                <h4>🌱 Why is it useful?</h4>

                <p>
                    ${escapeHTML(object.purpose || "More information coming soon.")}
                </p>

            </div>

            <div class="fun-fact">

                <h4>✨ Did you know?</h4>

                <p>
                    ${escapeHTML(object.fun_fact || "Keep exploring to discover more!")}
                </p>

            </div>

            <button class="speak-button" id="speakButton" type="button">

                🔊 Read this discovery aloud

            </button>

        </article>

    `;

    document.getElementById("speakButton").addEventListener("click", () => {

        readDiscoveryAloud(object);

    });

}


// ==========================================
// EVENT LISTENERS
// ==========================================

welcomeStartBtn.addEventListener(
    "click",
    startWelcomeExperience
);

startButton.addEventListener("click", startCamera);

stopButton.addEventListener("click", stopCamera);


// ==========================================
// WINDOW RESIZE
// ==========================================

window.addEventListener("resize", () => {

    if (video.readyState >= HTMLMediaElement.HAVE_CURRENT_DATA) {

        resizeCanvas();

    }

});


// ==========================================
// CLEANUP
// ==========================================

window.addEventListener("beforeunload", () => {

    detectionRunning = false;

    if (cameraStream) {

        cameraStream.getTracks().forEach(track => track.stop());

    }

    stopNarration();

    greetingAudio.pause();

});


// ==========================================
// INITIAL UI
// ==========================================

renderHistory();

console.log("[VISION SPEAK] Application initialized.");
