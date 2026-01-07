// Frontend Configuration
// Azure Subscription Order Portal Configuration

window.CONFIG = {
    // Camunda REST API endpoint - using relative path (frontend at /camunda/webapps/frontend/, API at /engine-rest/)
    // REST API is at root: /engine-rest, not /camunda/engine-rest
    CAMUNDA_BASE_URL: '',
    
    // Process definition key
    PROCESS_KEY: 'SubscriptionOrderProcess',

    // Base URL for backend API (function-worker). Leave empty to use relative '/api'.
    // Example (ACI FQDN): 'http://function-worker-rg-camunda-dev-ne-01.northeurope.azurecontainer.io:7071/api'
    API_BASE_URL: '',
    
    // Environment indicator
    ENVIRONMENT: 'development',
    
    // Simulation mode flag (no actual subscriptions created)
    SIMULATION_MODE: true,
    
    // Application metadata
    VERSION: '1.0.0',
    BUILD_DATE: new Date().toISOString()
};

// Log configuration in development
if (window.CONFIG.ENVIRONMENT === 'development' || window.location.hostname === 'localhost') {
    console.log('Frontend Configuration:', window.CONFIG);
}