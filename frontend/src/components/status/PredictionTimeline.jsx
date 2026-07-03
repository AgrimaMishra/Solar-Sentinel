function PredictionTimeline({ risk }) {
    const timeline = [
        { time: "T-20 min", status: "Stable" },
        { time: "T-15 min", status: "Stable" },
        { time: "T-10 min", status: risk },
        { time: "Now", status: risk },
    ];

    return (
        <div className="panel">
            <h2>Prediction Timeline</h2>

            <div className="timeline">
                {timeline.map((item, index) => (
                    <div className="timeline-item" key={index}>
                        <span>{item.time}</span>
                        <strong>{item.status}</strong>
                    </div>
                ))}
            </div>
        </div>
    );
}

export default PredictionTimeline;