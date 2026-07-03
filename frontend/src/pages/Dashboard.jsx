import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../services/api";

import PageLayout from "../components/layout/PageLayout";
import MetricCard from "../components/cards/MetricCard";
import SolarChart from "../components/charts/SolarChart";
import SolarActivitySummary from "../components/cards/SolarActivitySummary";
import AlertBanner from "../components/status/AlertBanner";
import DecisionSupport from "../components/status/DecisionSupport";
import ModelInfo from "../components/cards/ModelInfo";

import "../styles/dashboard.css";
import "../styles/header.css";

function Dashboard() {
    const [prediction, setPrediction] = useState(null);
    const [solarData, setSolarData] = useState([]);

    useEffect(() => {
        api.get("/predict")
            .then((res) => setPrediction(res.data))
            .catch(console.error);

        api.get("/solar-data")
            .then((res) => setSolarData(res.data))
            .catch(console.error);
    }, []);

    if (!prediction) {
        return <h2 className="loading">Initializing Mission Control...</h2>;
    }

    return (
        <PageLayout>
            <div className="mission-overview">
                <h1>Solar Sentinel Mission Control</h1>

                <p>
                Space weather intelligence platform powered by processed
                Aditya-L1 SoLEXS and HEL1OS observations for AI-driven
                solar flare forecasting and early warning.
                </p>
            </div>

            <div className="cards">
                <MetricCard
                    title="Flare Probability"
                    value={`${prediction.probability_percent}%`}
                    subtitle="Next 5 minutes"
                    progress={prediction.probability_percent}
                />

                <MetricCard
                    title="Risk Level"
                    value={prediction.risk}
                    subtitle="Operational severity"
                />

                <MetricCard
                    title="Prediction"
                    value={prediction.prediction === 1 ? "Flare Expected" : "No Flare"}
                    subtitle="AI forecast"
                />

                <MetricCard
                    title="Data Source"
                    value="Aditya-L1"
                    subtitle="SoLEXS + HEL1OS"
                />
            </div>

            <div className="dashboard-grid">
                <div className="panel">
                    <h2>Solar Activity Overview</h2>

                    <div className="charts-grid compact-charts">
                        <SolarChart
                            title="Soft X-Ray Activity (SoLEXS)"
                            data={solarData}
                            dataKey="soft_xray"
                        />

                        <SolarChart
                            title="Hard X-Ray Activity (HEL1OS)"
                            data={solarData}
                            dataKey="hard_xray"
                        />
                    </div>

                    <Link className="page-link" to="/live">
                        View Data Monitoring
                    </Link>
                </div>

                <SolarActivitySummary data={solarData} />
            </div>

            <div className="dashboard-row">
                <div className="panel">
                    <h2>Recent Alert Status</h2>
                    <AlertBanner
                        risk={prediction.risk}
                        prediction={prediction.prediction}
                    />
                    <Link className="page-link" to="/alerts">
                        View Alerts & Logs
                    </Link>
                </div>

                <DecisionSupport
                    risk={prediction.risk}
                    prediction={prediction.prediction}
                />

                <div className="panel">
                    <ModelInfo prediction={prediction} />
                    <Link className="page-link" to="/system">
                        View System Health
                    </Link>
                </div>
            </div>
        </PageLayout>
    );
}

export default Dashboard;
