window.bridge = {
    closeApp: function() {
        fetch("http://localhost:5000/api/close", {
            method: "POST",
            mode: "cors",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({})
        }).then(response => {
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return response.json();
        }).catch(error => {
            console.error('Error closing app:', error);
        });
    },

    lights: {
        toggleLight: async function(room) {
            await fetch(`http://localhost:5000/api/lights/${room}/toggle`, {
                method: "POST",
                mode: "cors",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({})
            }).then(response => {
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }
                return response.json();
            }).then(data => {
                console.log('Light toggled:', data);
            }).catch(error => {
                console.error('Error toggling light:', error);
            });
        },

        getStats: async function() {
            await fetch("http://localhost:5000/api/lights/status", {
                method: "GET",
                mode: "cors",
                headers: {
                    "Content-Type": "application/json"
                }
            }).then(response => {
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }
                return response.json();
            }).catch(error => {
                console.error('Error fetching light status:', error);
            });
        },
    },
};
