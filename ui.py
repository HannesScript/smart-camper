"""
Smart Camper UI - Main Application Entry Point
This file provides the main entry point for the Smart Camper UI application.
All widget code has been organized into separate modules for better maintainability.
"""

try:
    from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget
    from PyQt6.QtWebEngineWidgets import QWebEngineView, QWebEnginePage
    from PyQt6.QtWebEngineCore import QWebEngineUrlRequestInterceptor
    from PyQt6.QtCore import QUrl
    from PyQt6.QtGui import QKeySequence
    from PyQt6.QtWidgets import QShortcut
except ImportError:
    from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget
    from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEnginePage
    from PyQt5.QtWebEngineCore import QWebEngineUrlRequestInterceptor
    from PyQt5.QtCore import QUrl
    from PyQt5.QtGui import QKeySequence
    from PyQt5.QtWidgets import QShortcut
import sys
import os
from PyQt6.QtCore import QFileSystemWatcher

from ui.web_bridge import WebBridge  # Import the WebBridge class

class RequestInterceptor(QWebEngineUrlRequestInterceptor):
    def __init__(self, html_path):
        super().__init__()
        self.html_path = html_path

    def interceptRequest(self, info):
        url = info.requestUrl()
        if url.isLocalFile():
            path = url.toLocalFile()
            if not os.path.exists(path):
                info.redirect(QUrl.fromLocalFile(self.html_path))

# Add the current directory to Python path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

class SmartCamperMainWindow(QMainWindow):
    """Main window for the Smart Camper UI application"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Camper")
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)  # Remove margins
        layout.setSpacing(0)  # Remove spacing between widgets

        # Create web engine view
        self.web_view = QWebEngineView()
        layout.addWidget(self.web_view)

        # Trigger InspectElement action to open DevTools
        self.web_view.page().triggerAction(QWebEnginePage.WebAction.InspectElement)
 
        # Load the HTML file (adjust path as needed)
        self.html_path = os.path.join(current_dir, "index.html")
        if os.path.exists(self.html_path):
            self.web_view.load(QUrl.fromLocalFile(self.html_path))
            # reload index.html on client‐side routes without extensions
            self.web_view.urlChanged.connect(self._handle_url_change)
        else:
            self.web_view.setHtml("<h1>Smart Camper UI</h1><p>HTML file not found</p>")
            
    def _handle_url_change(self, url):
        # if navigating to a path without a file extension, reload index.html
        if url.isLocalFile():
            path = url.toLocalFile()
            if os.path.splitext(path)[1] == "":
                self.web_view.load(QUrl.fromLocalFile(self.html_path))

def run_ui():
    """Main function to run the Smart Camper UI"""
    os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = "--disable-web-security --allow-running-insecure-content --disable-site-isolation-trials --unsafely-treat-insecure-origin-as-secure=http://localhost:5000"
    app = QApplication(sys.argv)
    
    # Set application properties
    app.setApplicationName("Smart Camper Controls")
    app.setApplicationVersion("1.0")
    app.setOrganizationName("Cycoran Family Systems")
    
    # Create and show main window
    window = SmartCamperMainWindow()
    window.show()
    window.resize(1024, 600)  # Set initial size (adjust as needed)
    
    # Add fullscreen toggle with F11
    shortcut = QShortcut(QKeySequence("F11"), window)
    shortcut.activated.connect(lambda: window.showFullScreen() if not window.isFullScreen() else window.showNormal())
    
    # Start the web bridge for API communication
    bridge = WebBridge()
    bridge;  # Keep a reference to prevent garbage collection
    
    # Set up hot reloading for file changes
    watcher = QFileSystemWatcher()
    watcher.addPath(current_dir)
    watcher.fileChanged.connect(lambda path: window.web_view.page().triggerAction(QWebEnginePage.WebAction.ReloadAndBypassCache) if path.endswith(('.html', '.js', '.css')) else None)
        
    # Start event loop
    sys.exit(app.exec())
