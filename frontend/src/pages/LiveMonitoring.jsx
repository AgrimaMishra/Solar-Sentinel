import { useEffect, useState } from "react";
import api from "../services/api";

import PageLayout from "../components/layout/PageLayout";
import SolarChart from "../components/charts/SolarChart";
import SolarActivitySummary from "../components/cards/SolarActivitySummary";

import "../styles/dashboard.css";
import "../styles/header.css";

function LiveMonitoring() {
    const [solarData, setSolarData] = useState([]);

    useEffect(() => {
        api.get("/solar-data")
            .then((res) => setSolarData(res.data))
            .catch(console.error);
    }, []);

    return (
        <PageLayout>
            <SolarActivitySummary data={solarData} />

            <div className="charts-grid">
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
        </PageLayout>
    );
}

export default LiveMonitoring;