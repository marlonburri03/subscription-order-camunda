// Frontend Configuration
// Azure Subscription Order Portal Configuration

window.CONFIG = {
    // Camunda REST API endpoint - direct calls (no Azure Function middleware)
    CAMUNDA_BASE_URL: window.location.hostname === 'localhost' 
        ? 'http://localhost:8080'
        : 'http://camunda-dev-marlob.northeurope.azurecontainer.io:8080',
    
    // Process definition key
    PROCESS_KEY: 'SubscriptionOrderProcess',
    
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