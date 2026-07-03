function ProbabilityGauge({ probability }) {
    const rotation = (probability / 100) * 180 - 90;

    return (
        <div className="panel gauge-panel">
            <h2>Flare Probability Gauge</h2>

            <div className="custom-gauge">
                <div className="gauge-arc"></div>

                <div
                    className="gauge-needle"
                    style={{ transform: `rotate(${rotation}deg)` }}
                ></div>

                <div className="gauge-center"></div>
            </div>

            <h1>{probability}%</h1>
            <p>Model probability for flare occurrence in next 5 minutes</p>
        </div>
    );
}

export default ProbabilityGauge;