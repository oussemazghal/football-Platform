import tensorflow as tf
import tf2onnx
import onnx

def convert_to_onnx():
    """Convertit le modèle TensorFlow en ONNX"""
    # Charger le modèle entraîné
    model = tf.keras.models.load_model("ai-model/model/lstm_model.h5")
    
    # Spécifier la signature d'entrée
    input_signature = [tf.TensorSpec([1, 15, 8], tf.float32, name='input')]
    
    # Conversion ONNX
    onnx_model, _ = tf2onnx.convert.from_keras(
        model, 
        input_signature, 
        opset=13
    )
    
    # Sauvegarde
    with open("ai-model/model/performance_predictor.onnx", "wb") as f:
        f.write(onnx_model.SerializeToString())
    
    print("✅ Modèle converti en ONNX: performance_predictor.onnx")

if __name__ == "__main__":
    convert_to_onnx()