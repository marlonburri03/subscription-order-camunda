// Frontend Configuration
// Azure Subscription Order Portal Configuration

window.CONFIG = {
    // Camunda REST API endpoint - using relative path (frontend at /frontend/, API at /camunda/)
    // Same origin = no CORS issues, same-site cookies work
    CAMUNDA_BASE_URL: '/camunda',
    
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