function StatusBanner() {

    const time = new Date().toLocaleString();

    return (

        <div className="status-banner">

            <div>

                🟢 <strong>System Online</strong>

            </div>

            <div>

                Last Updated: {time}

            </div>

        </div>

    );

}

export default StatusBanner;