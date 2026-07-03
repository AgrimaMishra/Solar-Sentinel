import { useEffect, useState } from "react";
import api from "../services/api";

import PageLayout from "../components/layout/PageLayout";
import AlertBanner from "../components/status/AlertBanner";
import MissionLog from "../components/status/MissionLog";
import DecisionSupport from "../components/status/DecisionSupport";

import "../styles/dashboard.css";
import "../styles/header.css";

function Alerts() {
    const [prediction, setPrediction] = useState(null);

    useEffect(() => {
        api.get("/predict")
            .then((res) => setPrediction(res.data))
            .catch(console.error);
    }, []);

    if (!prediction) {
        return <h2 className="loading">Loading alerts...</h2>;
    }

    return (
        <PageLayout>
            <AlertBanner
                risk={prediction.risk}
                prediction={prediction.prediction}
            />

            <DecisionSupport
                risk={prediction.risk}
                prediction={prediction.prediction}
            />

            <MissionLog
                risk={prediction.risk}
                prediction={prediction.prediction}
            />
        </PageLayout>
    );
}

export default Alerts;