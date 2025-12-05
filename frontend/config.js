// Frontend Configuration
// This file is replaced during CI/CD deployment with actual values

window.CONFIG = {
    // API endpoint - replaced during deployment
    API_BASE_URL: window.location.hostname === 'localhost' 
        ? 'http://localhost:7071/api'
        : '${API_BASE_URL}',  // Replaced by CI/CD
    
    // Environment indicator
    ENVIRONMENT: '${ENVIRONMENT}',  // Replaced by CI/CD
    
    // Simulation mode flag
    SIMULATION_MODE: '${SIMULATION_MODE}' === 'true',  // Replaced by CI/CD - converted to boolean
    
    // Application metadata
    VERSION: '1.0.0',
    BUILD_DATE: '${BUILD_DATE}'  // Replaced by CI/CD
};

// Log configuration in development
if (window.CONFIG.ENVIRONMENT === 'development' || window.location.hostname === 'localhost') {
    console.log('Frontend Configuration:', window.CONFIG);
}
