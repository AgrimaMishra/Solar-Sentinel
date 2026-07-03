import { useEffect, useState } from "react";
import api from "../services/api";

import PageLayout from "../components/layout/PageLayout";
import ProbabilityGauge from "../components/cards/ProbabilityGauge";
import MetricCard from "../components/cards/MetricCard";
import DecisionSupport from "../components/status/DecisionSupport";
import PredictionTimeline from "../components/status/PredictionTimeline";

import "../styles/dashboard.css";
import "../styles/header.css";

function Prediction() {
    const [prediction, setPrediction] = useState(null);

    useEffect(() => {
        api.get("/predict")
            .then((res) => setPrediction(res.data))
            .catch(console.error);
    }, []);

    if (!prediction) {
        return <h2 className="loading">Loading prediction...</h2>;
    }

    return (
        <PageLayout>
            <ProbabilityGauge probability={prediction.probability_percent} />

            <div className="cards">
                <MetricCard
                    title="Flare Probability"
                    value={`${prediction.probability_percent}%`}
                    subtitle="Current model output"
                    progress={prediction.probability_percent}
                />

                <MetricCard
                    title="Risk Level"
                    value={prediction.risk}
                    subtitle="Operational severity"
                />

                <MetricCard
                    title="Prediction"
                    value={
                        prediction.prediction === 1
                            ? "Flare Expected"
                            : "No Flare"
                    }
                    subtitle="Next 5 minutes"
                />
            </div>

            <DecisionSupport
                risk={prediction.risk}
                prediction={prediction.prediction}
            />

            <PredictionTimeline risk={prediction.risk} />
        </PageLayout>
    );
}

export default Prediction;