function DecisionSupport({ risk, prediction }) {
    let title = "Solar Conditions Stable";
    let actions = [
        "Continue normal monitoring",
        "Maintain standard observation cycle",
        "No immediate operational action required"
    ];

    if (risk === "Moderate") {
        title = "Moderate Solar Activity Detected";
        actions = [
            "Continue close monitoring",
            "Increase attention to X-ray flux trends",
            "Keep mission operators informed"
        ];
    }

    if (risk === "High" || risk === "Critical" || prediction === 1) {
        title = "Elevated Solar Flare Risk";
        actions = [
            "Notify mission operators",
            "Monitor satellite-sensitive operations",
            "Prepare early warning communication",
            "Track rapid changes in X-ray flux"
        ];
    }

    return (
        <div className="panel decision-panel">
            <h2>Decision Support</h2>
            <h3>{title}</h3>

            <ul>
                {actions.map((action, index) => (
                    <li key={index}>{action}</li>
                ))}
            </ul>
        </div>
    );
}

export default DecisionSupport;