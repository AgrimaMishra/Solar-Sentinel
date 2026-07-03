function RecentAlerts({ risk, prediction }) {
    const alerts = prediction === 1
        ? [
            "🚨 Solar flare warning generated",
            `🔴 Risk level detected as ${risk}`,
            "🛰 Mission systems advised to monitor space weather",
        ]
        : [
            "🟢 Solar conditions currently stable",
            `📉 Risk level detected as ${risk}`,
            "🛰 SoLEXS and HEL1OS observations under monitoring",
        ];

    return (
        <div className="panel">
            <h2>Recent Alerts</h2>

            <div className="alert-list">
                {alerts.map((alert, index) => (
                    <div className="alert-item" key={index}>
                        {alert}
                    </div>
                ))}
            </div>
        </div>
    );
}

export default RecentAlerts;