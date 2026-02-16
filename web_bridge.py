from flask import Flask, jsonify
from flask_cors import CORS
import os
import threading
import global_vars as gv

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
                gv.lights_ceiling = not gv.lights_ceiling
                return jsonify({"status": "success", "light": "ceiling", "state": gv.lights_ceiling})
            elif light_id == 'floor':
                gv.lights_floor = not gv.lights_floor
                return jsonify({"status": "success", "light": "floor", "state": gv.lights_floor})
            elif light_id == 'kitchen':
                gv.lights_kitchen = not gv.lights_kitchen
                return jsonify({"status": "success", "light": "kitchen", "state": gv.lights_kitchen})
            elif light_id == 'livingarea':
                gv.lights_livingarea = not gv.lights_livingarea
                return jsonify({"status": "success", "light": "livingarea", "state": gv.lights_livingarea})
            elif light_id == 'outside':
                gv.lights_outside = not gv.lights_outside
                return jsonify({"status": "success", "light": "outside", "state": gv.lights_outside})
            else:
                return jsonify({"error": "Invalid light ID"}), 400
        self.control_lights = control_lights
        
        @self.app.route('/api/lights/status', methods=['GET'])
        def get_lights_status():
            """Get the status of all lights."""
            return jsonify({
                "ceiling": gv.lights_ceiling,
                "floor": gv.lights_floor,
                "kitchen": gv.lights_kitchen,
                "livingarea": gv.lights_livingarea,
                "outside": gv.lights_outside
            })
        self.get_lights_status = get_lights_status
