const tf = require('@tensorflow/tfjs');
const use = require('@tensorflow-models/universal-sentence-encoder');
const readline = require('readline');

// 1. Define Knowledge Base (Intents)
const dataset = {
    "greeting": { patterns: ["hi", "hello", "hey"], response: "Hello! How can I help you today?" },
    "goodbye": { patterns: ["bye", "see you", "exit"], response: "Goodbye! Have a great day." },
    "help": { patterns: ["help", "what can you do", "support"], response: "I can assist with greetings and basic queries!" }
};

let model;
let intentEmbeddings = {};

// 2. Load Model & Pre-calculate Meanings
async function initBot() {
    console.log("⏳ Loading Model... Please wait.");
    model = await use.load();
    
    // We "embed" our patterns into math vectors so the bot understands them
    for (let intent in dataset) {
        intentEmbeddings[intent] = await model.embed(dataset[intent].patterns);
    }
    console.log("✅ Bot is ready! Type 'exit' to stop.");
    askQuestion();
}

// 3. Logic to Match User Input to Intent
async function getResponse(userInput) {
    const userEmbedding = await model.embed([userInput]);
    let bestMatch = "unknown";
    let highestScore = 0;

    for (let intent in intentEmbeddings) {
        // Calculate similarity using Matrix Multiplication (Cosine Similarity)
        const scoreTensor = tf.matMul(userEmbedding, intentEmbeddings[intent], false, true);
        const scores = await scoreTensor.data();
        const maxScore = Math.max(...scores);

        if (maxScore > highestScore) {
            highestScore = maxScore;
            bestMatch = intent;
        }
    }

    // Threshold: Only respond if we are at least 65% sure
    return highestScore > 0.65 ? dataset[bestMatch].response : "I'm sorry, I didn't quite get that.";
}

// 4. Command Line Interface
const rl = readline.createInterface({ input: process.stdin, output: process.stdout });

function askQuestion() {
    rl.question("You: ", async (msg) => {
        if (msg.toLowerCase() === 'exit') return rl.close();
        
        const reply = await getResponse(msg);
        console.log("Bot:", reply);
        askQuestion();
    });
}
hel
initBot();