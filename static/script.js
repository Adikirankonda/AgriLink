// API endpoint - change this if your backend runs on a different port
const API_URL = "http://localhost:8000"; // FastAPI default port
// Alternative: const API_URL = "http://localhost:5000"; // Flask default port

// Check API connection on page load
async function checkAPIConnection() {
  try {
    const response = await fetch(`${API_URL}/schemes`, {
      method: "GET",
      headers: { "Content-Type": "application/json" }
    });
    return response.ok;
  } catch (error) {
    return false;
  }
}

document.addEventListener("DOMContentLoaded", async () => {
  const form = document.getElementById("cropForm");
  const resultBox = document.getElementById("results");

  if (!form) {
    console.error("Form not found");
    return;
  }

  // Check API connection and show warning if needed
  const isConnected = await checkAPIConnection();
  if (!isConnected) {
    console.warn("⚠️ Backend API not reachable. Make sure the server is running.");
    // Optionally show a banner or notification
    const warningBanner = document.createElement("div");
    warningBanner.style.cssText = `
      background: #fef3c7;
      border: 1px solid #f59e0b;
      color: #92400e;
      padding: 0.75rem 1rem;
      border-radius: 8px;
      margin-bottom: 1rem;
      font-size: 0.9rem;
    `;
    warningBanner.innerHTML = `
      ⚠️ <strong>Backend server not detected.</strong> 
      Please start the server: <code>python api.py</code> or <code>python app.py</code>
    `;
    const card = form.closest(".card");
    if (card) {
      card.insertBefore(warningBanner, form);
    }
  }

  // Form submission handler
  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    // Get form values
    const input = {
      N: parseFloat(document.getElementById("n").value),
      P: parseFloat(document.getElementById("p").value),
      K: parseFloat(document.getElementById("k").value),
      ph: parseFloat(document.getElementById("ph").value),
      temperature: parseFloat(document.getElementById("temp").value) || 0,
      humidity: parseFloat(document.getElementById("humidity").value) || 0,
      rainfall: parseFloat(document.getElementById("rainfall").value) || 0
    };

    // Validate required fields
    if (!input.N || !input.P || !input.K || !input.ph) {
      alert("Please fill in all required fields (N, P, K, pH)");
      return;
    }

    // Show loading state
    resultBox.style.display = "block";
    resultBox.innerHTML = `
      <h3>🔄 Analyzing...</h3>
      <p>Processing your farm data...</p>
    `;

    try {
      // Send prediction request to API
      const response = await fetch(`${API_URL}/predict`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(input)
      });

      const data = await response.json();

      if (data.error) {
        resultBox.innerHTML = `
          <h3>❌ Error</h3>
          <p>${data.error}</p>
          <p style="font-size: 0.9rem; color: #64748b; margin-top: 1rem;">
            Make sure the backend server is running:<br>
            <code>python api.py</code> or <code>python app.py</code>
          </p>
        `;
        return;
      }

      // Display results
      resultBox.innerHTML = `
        <h3>🌾 Recommended Crop</h3>
        <div style="background: white; padding: 1.2rem; border-radius: 12px; margin: 1rem 0;">
          <p style="font-size: 1.5rem; font-weight: 800; color: #16a34a; margin-bottom: 0.5rem;">
            ${data.predicted_crop.toUpperCase()}
          </p>
        </div>
        
        <div style="margin-top: 1.5rem;">
          <h4 style="color: #022c22; margin-bottom: 0.8rem;">📋 Recommendations:</h4>
          <div style="background: white; padding: 1rem; border-radius: 10px; margin-bottom: 0.8rem;">
            <strong>Fertilizer:</strong> ${data.recommended_fertilizer || "Not available"}
          </div>
          <div style="background: white; padding: 1rem; border-radius: 10px;">
            <strong>Pesticide:</strong> ${data.recommended_pesticide || "Not available"}
          </div>
        </div>
      `;
    } catch (error) {
      console.error("Error:", error);
      
      // Determine error type and provide specific guidance
      let errorMessage = "Could not connect to the prediction server.";
      let troubleshooting = "";
      
      if (error.name === "TypeError" && error.message.includes("fetch")) {
        errorMessage = "Network error: Cannot reach the backend server.";
        troubleshooting = `
          <div style="background: #f1f5f9; padding: 1rem; border-radius: 8px; margin-top: 1rem;">
            <strong>🔧 Troubleshooting Steps:</strong>
            <ol style="margin: 0.5rem 0; padding-left: 1.5rem; color: #475569;">
              <li>Open terminal/command prompt</li>
              <li>Navigate to project folder: <code>cd path/to/agrilink-html-css</code></li>
              <li>Start the backend server:
                <ul style="margin-top: 0.5rem;">
                  <li><code>python api.py</code> (for FastAPI on port 8000)</li>
                  <li>OR <code>python app.py</code> (for Flask on port 5000)</li>
                </ul>
              </li>
              <li>Wait for "Server started" message</li>
              <li>Refresh this page and try again</li>
            </ol>
            <p style="margin-top: 0.75rem; color: #64748b; font-size: 0.85rem;">
              <strong>Note:</strong> If using Flask, update <code>API_URL</code> in script.js to port 5000
            </p>
          </div>
        `;
      } else if (error.message.includes("CORS")) {
        errorMessage = "CORS (Cross-Origin) error detected.";
        troubleshooting = `
          <p style="font-size: 0.9rem; color: #64748b; margin-top: 1rem;">
            Make sure CORS is enabled in your backend. Check <code>api.py</code> for CORS middleware.
          </p>
        `;
      } else {
        troubleshooting = `
          <p style="font-size: 0.9rem; color: #64748b; margin-top: 1rem;">
            <strong>Common Issues:</strong><br>
            1. Backend server not running - Start with <code>python api.py</code><br>
            2. Wrong port - Check if server is on port 8000 (FastAPI) or 5000 (Flask)<br>
            3. Firewall blocking - Allow Python/uvicorn through firewall<br>
            4. Model not trained - Run <code>python train_model.py</code> first
          </p>
        `;
      }
      
      resultBox.innerHTML = `
        <h3>❌ Connection Error</h3>
        <p>${errorMessage}</p>
        <p style="font-size: 0.9rem; color: #64748b; margin-top: 0.5rem;">
          <strong>Server URL:</strong> <code>${API_URL}</code>
        </p>
        ${troubleshooting}
        <div style="background: #ecfdf5; border-left: 4px solid #16a34a; padding: 1rem; margin-top: 1rem; border-radius: 4px;">
          <strong>✅ Quick Test:</strong> Open <a href="${API_URL}/docs" target="_blank" style="color: #16a34a;">${API_URL}/docs</a> in a new tab to verify the API is running.
        </div>
      `;
    }
  });

  // GPS location handler (already defined in crop.html, but keeping for compatibility)
  window.getLocation = function () {
    if (!navigator.geolocation) {
      alert("Geolocation not supported by your browser");
      return;
    }

    navigator.geolocation.getCurrentPosition(
      (position) => {
        // Placeholder values - in production, connect to weather API
        document.getElementById("temp").value = 28;
        document.getElementById("humidity").value = 72;
        document.getElementById("rainfall").value = 120;
        alert("Climate values auto-filled using GPS location");
      },
      (error) => {
        alert("Could not get your location. Please enter values manually.");
      }
    );
  };
});
