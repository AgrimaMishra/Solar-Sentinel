function SolarActivitySummary({ data }) {
    if (!data || data.length === 0) {
        return <div className="panel">Loading solar activity summary...</div>;
    }

    const latest = data[data.length - 1];

    const softValues = data.map((item) => item.soft_xray);
    const hardValues = data.map((item) => item.hard_xray);

    const softAvg = softValues.reduce((a, b) => a + b, 0) / softValues.length;
    const hardAvg = hardValues.reduce((a, b) => a + b, 0) / hardValues.length;

    const softPeak = Math.max(...softValues);
    const hardPeak = Math.max(...hardValues);

    const trend =
        latest.soft_xray > softAvg || latest.hard_xray > hardAvg
            ? "Increasing"
            : "Stable";

    return (
        <div className="panel activity-summary">
            <h2>Solar Activity Summary</h2>

            <div className="activity-grid">
                <p><span>Soft X-Ray Current</span><strong>{latest.soft_xray.toFixed(2)}</strong></p>
                <p><span>Hard X-Ray Current</span><strong>{latest.hard_xray.toFixed(2)}</strong></p>
                <p><span>Soft Peak</span><strong>{softPeak.toFixed(2)}</strong></p>
                <p><span>Hard Peak</span><strong>{hardPeak.toFixed(2)}</strong></p>
                <p><span>Soft Average</span><strong>{softAvg.toFixed(2)}</strong></p>
                <p><span>Hard Average</span><strong>{hardAvg.toFixed(2)}</strong></p>
                <p><span>Flux Trend</span><strong>{trend}</strong></p>
            </div>
        </div>
    );
}

export default SolarActivitySummary;