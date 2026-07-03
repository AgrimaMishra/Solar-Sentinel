import Sidebar from "./Sidebar";
import Footer from "./Footer";

function PageLayout({ children }) {
    return (
        <div className="app-shell">
            <Sidebar />

            <main className="main-content">
                {children}
                <Footer />
            </main>
        </div>
    );
}

export default PageLayout;