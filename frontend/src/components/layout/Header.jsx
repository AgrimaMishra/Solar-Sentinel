import { Link } from "react-router-dom";

function Header() {
    return (
        <header className="header">
            <div>
                <h1>Solar Sentinel</h1>
                <p>AI Powered Solar Flare Early Warning System</p>
            </div>

            <nav className="nav-links">
                <Link to="/">Dashboard</Link>
                <Link to="/live">Monitoring</Link>
                <Link to="/prediction">Prediction</Link>
                <Link to="/insights">Insights</Link>
                <Link to="/alerts">Alerts</Link>
                <Link to="/system">System</Link>
            </nav>

            <div className="mission">
                <h3>Aditya-L1 Mission</h3>
                <p>SoLEXS + HEL1OS + ISRO Payload Data</p>
            </div>
        </header>
    );
}

export default Header;
