const express = require('express');
const { spawn } = require('child_process');
const path = require('path');
const app = express();
const PORT = 3000;

// 1. Middleware to parse JSON data from the frontend
app.use(express.json());

// 2. Serve the HTML interface (index.html) when the user visits http://localhost:3000
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'index.html'));
});

// 3. The API endpoint that connects Node.js to your Python AI model
app.post('/classify', (req, res) => {
    const userMessage = req.body.message;
    console.log(`[Log] Received message: "${userMessage}"`);

    // Call Python script: spawn(command, [file, argument])
    // Note: Use 'python3' if 'python' doesn't work on your system
    const pythonProcess = spawn('python', ['predict.py', userMessage]);

    let pythonOutput = "";

    // Collect data from Python's print statements
    pythonProcess.stdout.on('data', (data) => {
        pythonOutput += data.toString();
    });

    // When the Python script finishes its execution
    pythonProcess.on('close', (code) => {
        try {
            // Parse the JSON result sent from Python
            const result = JSON.parse(pythonOutput);
            console.log(`[Log] AI Result: ${result.result}`);

            // Send response back to the HTML page
            res.json({
                success: true,
                prediction: result.result
            });
        } catch (err) {
            console.error("[Error] Could not parse Python output:", pythonOutput);
            res.status(500).json({ error: "Failed to process AI prediction" });
        }
    });

    // Handle potential errors (like Python not being installed)
    pythonProcess.on('error', (err) => {
        console.error("[Error] Failed to start Python process:", err.message);
        res.status(500).json({ error: "Internal server error" });
    });
});

// Start the server
app.listen(PORT, () => {
    console.log(`--------------------------------------------------`);
    console.log(` Server is running at: http://localhost:${PORT}`);
    
    console.log(`--------------------------------------------------`);
});