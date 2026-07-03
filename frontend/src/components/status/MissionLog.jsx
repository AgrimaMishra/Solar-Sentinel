function MissionLog({ risk, prediction }) {
    const now = new Date();

    const logItems = [
        {
            time: now.toLocaleTimeString(),
            message: "Latest processed SoLEXS and HEL1OS sample loaded"
        },
        {
            time: now.toLocaleTimeString(),
            message: "Feature engineering pipeline executed"
        },
        {
            time: now.toLocaleTimeString(),
            message: "XGBoost inference completed"
        },
        {
            time: now.toLocaleTimeString(),
            message:
                prediction === 1
                    ? `Solar flare warning generated: ${risk} risk`
                    : `Solar condition classified as ${risk}`
        }
    ];

    return (
        <div className="panel">
            <h2>Mission Log</h2>

            <div className="mission-log">
                {logItems.map((item, index) => (
                    <div className="mission-log-item" key={index}>
                        <span>{item.time}</span>
                        <p>{item.message}</p>
                    </div>
                ))}
            </div>
        </div>
    );
}

export default MissionLog;
