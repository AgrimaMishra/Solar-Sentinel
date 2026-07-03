import { NavLink } from "react-router-dom";

function Sidebar() {
    return (
        <aside className="sidebar">
            <div className="sidebar-logo">
                <h2>SOLAR SENTINEL</h2>
                <p>Mission Control</p>
            </div>

            <nav className="sidebar-nav">
                <NavLink to="/">Dashboard</NavLink>
                <NavLink to="/live">Data Monitoring</NavLink>
                <NavLink to="/prediction">AI Prediction</NavLink>
                <NavLink to="/insights">AI Insights</NavLink>
                <NavLink to="/alerts">Alerts</NavLink>
                <NavLink to="/system">System Health</NavLink>
            </nav>

            <div className="sidebar-footer">
                <p>Aditya-L1</p>
                <span>SoLEXS + HEL1OS</span>
            </div>
        </aside>
    );
}

export default Sidebar;
