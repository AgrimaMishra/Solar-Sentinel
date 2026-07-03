import { BrowserRouter, Routes, Route } from "react-router-dom";

import Dashboard from "./pages/Dashboard";
import LiveMonitoring from "./pages/LiveMonitoring";
import Prediction from "./pages/Prediction";
import Insights from "./pages/Insights";
import Alerts from "./pages/Alerts";
import SystemHealth from "./pages/SystemHealth";

function App() {
    return (
        <BrowserRouter>
            <Routes>
                <Route path="/" element={<Dashboard />} />
                <Route path="/live" element={<LiveMonitoring />} />
                <Route path="/prediction" element={<Prediction />} />
                <Route path="/insights" element={<Insights />} />
                <Route path="/alerts" element={<Alerts />} />
                <Route path="/system" element={<SystemHealth />} />
            </Routes>
        </BrowserRouter>
    );
}

export default App;