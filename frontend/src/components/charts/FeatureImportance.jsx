function FeatureImportance({ data }) {
    return (
        <div className="panel">
            <h2>AI Decision Insights</h2>
            <p className="panel-subtitle">
                Top features influencing the XGBoost flare prediction
            </p>

            <div className="importance-list">
                {data.map((item, index) => (
                    <div className="importance-item" key={index}>
                        <div className="importance-label">
                            <span>{item.feature}</span>
                            <strong>{(item.importance * 100).toFixed(2)}%</strong>
                        </div>

                        <div className="importance-bar">
                            <div
                                className="importance-fill"
                                style={{ width: `${item.importance * 100}%` }}
                            ></div>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}

export default FeatureImportance;