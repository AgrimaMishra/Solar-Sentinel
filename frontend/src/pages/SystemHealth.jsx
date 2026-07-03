import { useEffect, useState } from "react";
import api from "../services/api";

import PageLayout from "../components/layout/PageLayout";
import ModelInfo from "../components/cards/ModelInfo";

import "../styles/dashboard.css";

function SystemHealth() {
    const [prediction, setPrediction] = useState(null);
    const [apiStatus, setApiStatus] = useState("CHECKING");

    useEffect(() => {
        api.get("/")
            .then(() => setApiStatus("ONLINE"))
            .catch(() => setApiStatus("OFFLINE"));

        api.get("/predict")
            .then((res) => setPrediction(res.data))
            .catch(console.error);
    }, []);

    if (!prediction) {
        return <h2 className="loading">Loading system health...</h2>;
    }

    return (
        <PageLayout>
            <div className="panel">
                <h2>System Health</h2>

                <div className="info-grid">
                    <p><span>Frontend</span><strong>ONLINE</strong></p>
                    <p><span>Backend API</span><strong>{apiStatus}</strong></p>
                    <p><span>Model Server</span><strong>{prediction.status}</strong></p>
                    <p><span>Model</span><strong>{prediction.model}</strong></p>
                    <p><span>Payload</span><strong>{prediction.payload}</strong></p>
                    <p><span>Prediction Window</span><strong>{prediction.prediction_window}</strong></p>
                </div>
            </div>

            <div style={{ marginTop: "25px" }}>
                <ModelInfo prediction={prediction} />
            </div>
        </PageLayout>
    );
}

export default SystemHealth;