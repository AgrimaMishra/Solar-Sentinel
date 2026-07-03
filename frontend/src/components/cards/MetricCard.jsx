function MetricCard({ title, value, subtitle, progress }) {
    return (
        <div className="metric-card">
            <p className="metric-title">{title}</p>
            <h2>{value}</h2>
            <p className="metric-subtitle">{subtitle}</p>

            {progress !== undefined && (
                <div className="metric-progress">
                    <div
                        className="metric-progress-fill"
                        style={{ width: `${progress}%` }}
                    ></div>
                </div>
            )}
        </div>
    );
}

export default MetricCard;