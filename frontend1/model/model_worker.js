// Web Worker pour l'inférence ONNX dans le frontend
let session = null;

// Chargement du modèle ONNX
async function loadModel() {
    try {
        const response = await fetch('/models/performance_predictor.onnx');
        const arrayBuffer = await response.arrayBuffer();
        
        // Initialisation ONNX Runtime
        session = await ort.InferenceSession.create(arrayBuffer);
        console.log('✅ Modèle ONNX chargé dans le Web Worker');
    } catch (error) {
        console.error('❌ Erreur chargement modèle:', error);
    }
}

// Prédiction asynchrone
async function predictPerformance(playerData) {
    if (!session) await loadModel();
    
    try {
        // Préparation des données d'entrée
        const inputTensor = new ort.Tensor('float32', playerData, [1, 15, 8]);
        
        // Inférence
        const results = await session.run({ input: inputTensor });
        const prediction = results.output.data[0];
        
        // Conversion en score 1-10
        const performanceScore = (prediction * 9) + 1; // 0-1 → 1-10
        
        return {
            success: true,
            score: Math.round(performanceScore * 10) / 10,
            confidence: prediction
        };
    } catch (error) {
        console.error('❌ Erreur prédiction:', error);
        return { success: false, error: error.message };
    }
}

// Écoute des messages du frontend
self.addEventListener('message', async (event) => {
    const { type, data } = event.data;
    
    if (type === 'PREDICT') {
        const result = await predictPerformance(data);
        self.postMessage({ type: 'PREDICTION_RESULT', data: result });
    }
    
    if (type === 'LOAD_MODEL') {
        await loadModel();
        self.postMessage({ type: 'MODEL_LOADED' });
    }
});