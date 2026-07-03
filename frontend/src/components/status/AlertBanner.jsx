function AlertBanner({ risk, prediction }) {

    const isAlert = prediction === 1;

    return (
        <div className={isAlert ? "alert-banner danger" : "alert-banner safe"}>
            {
                isAlert
                    ? `🚨 Solar Flare Warning — ${risk} Risk`
                    : "🟢 Solar Conditions Stable"
            }
        </div>
    );
}

export default AlertBanner;