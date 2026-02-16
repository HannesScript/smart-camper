from flask import Flask, jsonify
from flask_cors import CORS
import os
import threading
from global_vars import lights_kitchen,lights_livingarea,lights_outside

class WebBridge():
    def __init__(self):
        self.app = Flask(__name__)
        CORS(self.app)  # Enable CORS for all routes
        self.setup_routes()
        # Run the API server in a separate thread
        self.server_thread = threading.Thread(target=self._run_server, daemon=True)
        self.server_thread.start()
    
    def _run_server(self):
        """Run the Flask server"""
        self.app.run(host='localhost', port=5000)
        
    def setup_routes(self):
        @self.app.route('/api/close', methods=['POST'])
        def close_app():
            # Schedule the exit in a separate thread to allow response to be sent
            def delayed_exit():
                import time
                time.sleep(0.05)  # Small delay to allow response to be sent
                os._exit(0)
            
            threading.Thread(target=delayed_exit, daemon=True).start()
            return jsonify({"status": "closing"})
        self.close_app = close_app  # Keep a reference to the close_app function
        
        ###################################
        ### Light Control API Endpoints ###
        ###################################
        @self.app.route('/api/lights/<light_id>/toggle', methods=['POST'])
        def control_lights(light_id):
            """Control the specified light."""
            if light_id == 'ceiling':
                lights_ceiling = not lights_ceiling
                return jsonify({"status": "success", "light": "ceiling", "state": lights_ceiling})
            elif light_id == 'floor':
                lights_floor = not lights_floor
                return jsonify({"status": "success", "light": "floor", "state": lights_floor})
            elif light_id == 'kitchen':
                lights_kitchen = not lights_kitchen
                return jsonify({"status": "success", "light": "kitchen", "state": lights_kitchen})
            elif light_id == 'livingarea':
                lights_livingarea = not lights_livingarea
                return jsonify({"status": "success", "light": "livingarea", "state": lights_livingarea})
            elif light_id == 'outside':
                lights_outside = not lights_outside
                return jsonify({"status": "success", "light": "outside", "state": lights_outside})
            else:
                return jsonify({"error": "Invalid light ID"}), 400
        self.control_lights = control_lights
        
        @self.app.route('/api/lights/status', methods=['GET'])
        def get_lights_status():
            """Get the status of all lights."""
            return jsonify({
                "kitchen": lights_kitchen,
                "livingarea": lights_livingarea,
                "outside": lights_outside
            })
        self.get_lights_status = get_lights_status
