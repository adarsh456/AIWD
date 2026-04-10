const express = require('express');
const brain = require('brain.js');
const path = require('path');
const app = express();

app.use(express.json());

// 1. Create the AI "Brain"
const net = new brain.recurrent.LSTM();

// 2. Add Training Data (The AI learns from these examples)
const data = [
    { input: 'win cash prize now', output: 'spam' },
    { input: 'free gift card lottery', output: 'spam' },
    { input: 'how are you doing', output: 'ham' },
    { input: 'see you at the office', output: 'ham' },
    { input: 'click for free money', output: 'spam' }
];

// 3. Train the Model
console.log("AI Training started... Please wait about 15 seconds.");
// 3. Train the Model
console.log("AI Training started...");

// THIS IS THE LINE TO CHANGE:
net.train(data, { 
    iterations: 20,    // <--- CHANGE THIS: Lower = Faster & Less Memory, Higher = Smarter
    log: true,         // Shows progress in the terminal
    logPeriod: 10,     // Only prints a log every 10 steps
    errorThresh: 0.02  // How accurate it needs to be before stopping
});

console.log("AI Training Finished!");
console.log("AI Training Finished!");

// 4. Routes
app.get('/', (req, res) => res.sendFile(path.join(__dirname, 'index.html')));

app.post('/classify', (req, res) => {
    const prediction = net.run(req.body.message);
    res.json({ prediction: prediction || "Unknown" });
});

app.listen(3000, () => console.log("Server running: http://localhost:3000"));