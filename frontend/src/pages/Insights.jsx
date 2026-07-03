import { useEffect, useState } from "react";
import api from "../services/api";

import PageLayout from "../components/layout/PageLayout";
import FeatureImportance from "../components/charts/FeatureImportance";
import ModelInfo from "../components/cards/ModelInfo";

import "../styles/dashboard.css";
import "../styles/header.css";

function Insights() {
    const [prediction, setPrediction] = useState(null);
    const [featureImportance, setFeatureImportance] = useState([]);

    useEffect(() => {
        api.get("/predict")
            .then((res) => setPrediction(res.data))
            .catch(console.error);

        api.get("/feature-importance")
            .then((res) => setFeatureImportance(res.data))
            .catch(console.error);
    }, []);

    if (!prediction) {
        return <h2 className="loading">Loading insights...</h2>;
    }

    return (
        <PageLayout>
            <FeatureImportance data={featureImportance} />

            <div style={{ marginTop: "25px" }}>
                <ModelInfo prediction={prediction} />
            </div>
        </PageLayout>
    );
}

export default Insights;