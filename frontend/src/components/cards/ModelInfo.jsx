function ModelInfo({ prediction }) {
    return (
        <div className="model-info">
            <h2>Mission Status</h2>

            <div className="info-grid">
                <p><span>Model</span><strong>{prediction.model}</strong></p>
                <p><span>Payload</span><strong>{prediction.payload}</strong></p>
                <p><span>ROC-AUC</span><strong>{prediction.roc_auc}%</strong></p>
                <p><span>Threshold</span><strong>{prediction.threshold}%</strong></p>
                <p><span>Prediction Window</span><strong>{prediction.prediction_window}</strong></p>
                <p><span>Backend</span><strong>{prediction.status}</strong></p>
            </div>
            
        </div>
    );
}

export default ModelInfo;