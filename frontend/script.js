// Azure Subscription Order Form - JavaScript

// Configuration: Direct Camunda REST API calls
const CAMUNDA_BASE_URL = window.CONFIG?.CAMUNDA_BASE_URL || '';
// Hardcode the process key to avoid config mismatch
const PROCESS_KEY = 'SubscriptionOrderProcess';
const START_PROCESS_URL = `${CAMUNDA_BASE_URL}/engine-rest/process-definition/key/${PROCESS_KEY}/start`;
const SIMULATION_MODE = window.CONFIG?.SIMULATION_MODE !== undefined ? window.CONFIG.SIMULATION_MODE : true;

console.log('Frontend initialized');
console.log('Camunda Base URL:', CAMUNDA_BASE_URL);
console.log('Start Process URL:', START_PROCESS_URL);
console.log('Simulation Mode:', SIMULATION_MODE);

// Backend (function-worker) API base
const API_BASE = (window.CONFIG?.API_BASE_URL || '/api').replace(/\/$/, '');
console.log('API Base:', API_BASE);

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('orderForm');
    const submitButton = document.getElementById('submitButton');
    const successBanner = document.getElementById('successBanner');
    const formErrors = document.getElementById('formErrors');

    // Clear error when user types
    const inputs = form.querySelectorAll('input, select');
    inputs.forEach(input => {
        input.addEventListener('input', function() {
            clearError(this.id);
        });
    });

    // Form submission handler
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        // Clear all previous errors
        clearAllErrors();
        
        // Validate form
        if (validateForm()) {
            submitForm();
        } else {
            formErrors.classList.remove('hidden');
        }
    });

    function validateForm() {
        let isValid = true;

        // Validate Personal Details - First Responsible
        if (!validateField('firstResponsibleName', 'Bitte Namen eingeben')) {
            isValid = false;
        }
        if (!validateField('firstResponsibleShortname', 'Bitte Kurzname eingeben')) {
            isValid = false;
        }
        if (!validateEmail('firstResponsibleEmail')) {
            isValid = false;
        }

        // Validate Personal Details - Second Responsible
        if (!validateField('secondResponsibleName', 'Bitte Namen eingeben')) {
            isValid = false;
        }
        if (!validateField('secondResponsibleShortname', 'Bitte Kurzname eingeben')) {
            isValid = false;
        }
        if (!validateEmail('secondResponsibleEmail')) {
            isValid = false;
        }

        // Validate Billing Information
        if (!validateField('institute', 'Bitte Institut auswählen')) {
            isValid = false;
        }
        if (!validateField('projectName', 'Bitte Projekt-Name eingeben')) {
            isValid = false;
        }
        if (!validateField('initialCostcenter', 'Bitte Kostenstelle eingeben')) {
            isValid = false;
        }

        // Validate Subscription Type
        const subscriptionType = document.querySelector('input[name="subscriptionType"]:checked');
        if (!subscriptionType) {
            showError('subscriptionType', 'Bitte Subscription-Typ auswählen');
            isValid = false;
        }

        // Validate Environments (at least one must be selected)
        const selectedEnvironments = getSelectedEnvironments();
        if (selectedEnvironments.length === 0) {
            showError('environments', 'Bitte mindestens eine Umgebung auswählen');
            isValid = false;
        }

        // Validate Terms Agreement
        const termsAgreed = document.getElementById('termsAgreed');
        if (!termsAgreed.checked) {
            showError('termsAgreed', 'Sie müssen den Bedingungen zustimmen');
            isValid = false;
        }

        return isValid;
    }

    function validateField(fieldId, errorMessage) {
        const field = document.getElementById(fieldId);
        if (!field.value.trim()) {
            showError(fieldId, errorMessage);
            return false;
        }
        return true;
    }

    function validateEmail(fieldId) {
        const field = document.getElementById(fieldId);
        const emailRegex = /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i;
        
        if (!field.value.trim()) {
            showError(fieldId, 'Bitte E-Mail-Adresse eingeben');
            return false;
        }
        
        if (!emailRegex.test(field.value)) {
            showError(fieldId, 'Ungültige E-Mail-Adresse');
            return false;
        }
        
        return true;
    }

    function showError(fieldId, message) {
        const errorElement = document.getElementById('error-' + fieldId);
        if (errorElement) {
            errorElement.textContent = message;
            errorElement.classList.add('show');
        }
    }

    function clearError(fieldId) {
        const errorElement = document.getElementById('error-' + fieldId);
        if (errorElement) {
            errorElement.textContent = '';
            errorElement.classList.remove('show');
        }
        formErrors.classList.add('hidden');
    }

    function clearAllErrors() {
        const errorMessages = document.querySelectorAll('.error-message');
        errorMessages.forEach(error => {
            error.textContent = '';
            error.classList.remove('show');
        });
        formErrors.classList.add('hidden');
    }

    async function submitForm() {
        // Show loading state
        const buttonText = submitButton.querySelector('span') || submitButton;
        const originalText = buttonText.textContent;
        submitButton.disabled = true;
        buttonText.textContent = 'Wird gesendet...';
        
        // Get form values
        const subscriptionType = document.querySelector('input[name="subscriptionType"]:checked').value;
        const institute = document.getElementById('institute').value;
        const projectName = document.getElementById('projectName').value;
        const selectedEnvironments = getSelectedEnvironments();
        
        // Validate that at least one environment is selected
        if (selectedEnvironments.length === 0) {
            showError('formErrors', 'Bitte mindestens eine Umgebung auswählen');
            submitButton.disabled = false;
            buttonText.textContent = originalText;
            return;
        }
        
        // Extract environment from subscription type (devtest/production)
        const baseEnvironment = subscriptionType === 'with-network' || subscriptionType === 'devtest' ? 'dev' : 'prod';
        
        // Create a process instance for each selected environment
        const processPromises = selectedEnvironments.map(async environment => {
            // Generate subscription name: sub-projekt-environment (mit dev, prod, test)
            // Map environment names to short forms if needed
            const envMap = {
                'production': 'prod',
                'development': 'dev',
                'prod': 'prod',
                'dev': 'dev',
                'test': 'test'
            };
            const envShort = envMap[environment] || environment;
            const institutskurzel = institute || 'contoso';
            const subscriptionName = `sub-${institutskurzel}-${envShort}-${projectName}`.toLowerCase();
            
            // Create form data for this environment
            const formData = {
                variables: {
                    subscriptionName: {
                        value: subscriptionName
                    },
                    projectName: {
                        value: projectName
                    },
                    responsible: {
                        value: `${document.getElementById('firstResponsibleName').value} (${document.getElementById('firstResponsibleShortname').value})`
                    },
                    responsibleEmail: {
                        value: document.getElementById('firstResponsibleEmail').value
                    },
                    secondResponsible: {
                        value: `${document.getElementById('secondResponsibleName').value} (${document.getElementById('secondResponsibleShortname').value})`
                    },
                    secondResponsibleEmail: {
                        value: document.getElementById('secondResponsibleEmail').value
                    },
                    orgunit: {
                        value: document.getElementById('institute').value
                    },
                    cost_center: {
                        value: document.getElementById('initialCostcenter').value
                    },
                    subscriptionType: {
                        value: subscriptionType
                    },
                    workload: {
                        value: subscriptionType === 'production' ? 'Production' : 'DevTest'
                    },
                    environment: {
                        value: environment
                    },
                    environments: {
                        value: selectedEnvironments.join(', ')
                    },
                    termsAgreed: {
                        value: document.getElementById('termsAgreed').checked
                    },
                    simulationMode: {
                        value: SIMULATION_MODE
                    }
                }
            };

            console.log(`=== Camunda Subscription Order (${environment}) ===`);
            console.log('Submitting to Camunda:', START_PROCESS_URL);
            console.log('Subscription Name:', subscriptionName);
            console.log('Environment:', environment);
            console.log('Simulation Mode:', SIMULATION_MODE);
            console.log('=====================================');

            // Step 1: Fetch CSRF token by making a GET request to Camunda REST endpoint
            // This ensures the XSRF-TOKEN cookie is set by Camunda and exposes the X-XSRF-TOKEN header
            let csrfToken = '';
            try {
                console.log('Fetching CSRF token from Camunda...');
                console.log('Cookies BEFORE fetch:', document.cookie);
                // Call version endpoint: returns 200 and sets XSRF-TOKEN cookie
                const response = await fetch(`${CAMUNDA_BASE_URL}/engine-rest/version`, {
                    method: 'GET',
                    credentials: 'include'
                });
                console.log('Response status:', response.status);
                console.log('Cookies AFTER fetch:', document.cookie);
                
                // Get CSRF token from response header
                csrfToken = response.headers.get('X-XSRF-TOKEN') || '';
                console.log('CSRF Token from header:', csrfToken ? 'YES (' + csrfToken.substring(0, 20) + '...)' : 'NO');
            } catch (e) {
                console.warn('Warning: Could not prefetch CSRF token:', e);
            }

            // Step 2: Fallback to cookie if header didn't provide token
            if (!csrfToken) {
                csrfToken = getCookie('XSRF-TOKEN') || getCookie('X-CSRF-TOKEN') || '';
                console.log(`CSRF Token from cookie: ${csrfToken ? 'YES (' + csrfToken.substring(0, 20) + '...)' : 'NO'}`);
            }
            
            console.log(`Final CSRF Token: ${csrfToken ? 'YES (' + csrfToken.substring(0, 20) + '...)' : 'NO - CSRF validation may fail'}`);
            console.log('All cookies:', document.cookie);
            
            const headers = {
                'Content-Type': 'application/json',
                'X-Requested-With': 'XMLHttpRequest'
            };
            
            // Add CSRF token if available (required by Camunda's CSRFPreventionFilter)
            if (csrfToken) {
                // Camunda variants observed: some expect X-CSRF-TOKEN, others X-XSRF-TOKEN
                headers['X-CSRF-TOKEN'] = csrfToken;
                headers['X-XSRF-TOKEN'] = csrfToken;
            }
            
            return fetch(START_PROCESS_URL, {
                method: 'POST',
                headers: headers,
                credentials: 'include',  // Include cookies in request
                body: JSON.stringify(formData)
            })
            .then(response => {
                if (!response.ok) {
                    return response.text().then(text => {
                        throw new Error(`HTTP ${response.status}: ${text || response.statusText}`);
                    });
                }
                return response.json();
            })
            .then(data => {
                console.log(`✓ Process started for ${environment}:`, data);
                return {
                    environment: environment,
                    subscriptionName: subscriptionName,
                    processId: data.id,
                    success: true
                };
            });
        });

        // Execute all promises and handle results
        Promise.allSettled(processPromises)
            .then(results => {
                // Filter successful and failed results
                const successful = results.filter(r => r.status === 'fulfilled' && r.value?.success);
                const failed = results.filter(r => r.status === 'rejected' || !r.value?.success);
                
                if (successful.length > 0) {
                    const successCount = successful.length;
                    const successValues = successful.map(r => r.value);
                    showMultiSuccess(successValues);

                    // Repräsentativen Namen bestimmen (erster Erfolg oder deterministischer Fallback)
                    const firstEnv = selectedEnvironments[0];
                    const envMapRep = {
                        'production': 'prod',
                        'development': 'dev',
                        'prod': 'prod',
                        'dev': 'dev',
                        'test': 'test'
                    };
                    const envShortRep = envMapRep[firstEnv] || firstEnv || 'dev';
                    const representativeName = successValues[0]?.subscriptionName
                        ? successValues[0].subscriptionName
                        : `sub-${(institute || 'contoso')}-${envShortRep}-${projectName}`.toLowerCase();

                    // Send confirmation email after successful submission
                    sendConfirmationEmail({
                        subscriptionName: representativeName,
                        projectName: projectName,
                        subscriptionType: subscriptionType,
                        workload: subscriptionType === 'production' ? 'Production' : 'DevTest',
                        responsible: `${document.getElementById('firstResponsibleName').value} (${document.getElementById('firstResponsibleShortname').value})`,
                        responsibleEmail: document.getElementById('firstResponsibleEmail').value,
                        secondResponsible: `${document.getElementById('secondResponsibleName').value} (${document.getElementById('secondResponsibleShortname').value})`,
                        secondResponsibleEmail: document.getElementById('secondResponsibleEmail').value,
                        orgunit: institute,
                        cost_center: document.getElementById('initialCostcenter').value,
                        environments: selectedEnvironments.join(', ')
                    });
                }
                
                if (failed.length > 0) {
                    const failureMessage = failed.map(r => r.reason?.message || 'Unbekannter Fehler').join(', ');
                    showError('formErrors', `Fehler beim Absenden: ${failureMessage}`);
                }
            })
            .catch(error => {
                console.error('✗ Submission error:', error);
                showError('formErrors', `Fehler beim Absenden: ${error.message}`);
            })
            .finally(() => {
                // Reset button state
                submitButton.disabled = false;
                buttonText.textContent = originalText;
            });
    }

    /**
     * Send confirmation email to customer
     * @param {Object} orderData - Order details
     */
    async function sendConfirmationEmail(orderData) {
        try {
            // Send email via backend API endpoint
            const response = await fetch(`${API_BASE}/send-confirmation-email`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(orderData)
            });

            if (response.ok) {
                console.log('✓ Confirmation email sent successfully');
                return true;
            } else {
                console.warn('⚠️  Failed to send confirmation email, but order was submitted');
                return false;
            }
        } catch (error) {
            console.warn('⚠️  Email sending error (non-critical):', error.message);
            // Don't fail the submission if email fails
            return false;
        }
    }

    function getSelectedEnvironments() {
        const checkboxes = document.querySelectorAll('input[name="environments"]:checked');
        return Array.from(checkboxes).map(cb => cb.value);
    }

    function showSuccess(processInstanceId) {
        // Disable submit button
        submitButton.disabled = true;
        
        // Update success message with process instance ID
        const messageElement = successBanner.querySelector('.success-message') || successBanner;
        const baseMessage = 'Ihre Bestellung wurde erfolgreich übermittelt!';
        
        if (processInstanceId && processInstanceId !== 'N/A') {
            if (SIMULATION_MODE) {
                messageElement.innerHTML = `
                    <strong>${baseMessage}</strong><br>
                    <span style="font-size: 0.9em; opacity: 0.9;">
                        Simulation Mode - Prozess-ID: ${processInstanceId}
                    </span>
                `;
            } else {
                messageElement.innerHTML = `
                    <strong>${baseMessage}</strong><br>
                    <span style="font-size: 0.9em; opacity: 0.9;">
                        Prozess-ID: ${processInstanceId}
                    </span>
                `;
            }
        } else {
            messageElement.innerHTML = `<strong>${baseMessage}</strong>`;
        }
        
        // Show success banner
        successBanner.classList.add('show');
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });

        // Reset form after 3 seconds
        setTimeout(() => {
            form.reset();
            submitButton.disabled = false;
            successBanner.classList.remove('show');
        }, 3000);
    }

    function showMultiSuccess(results) {
        // Disable submit button
        submitButton.disabled = true;
        
        // Update success message with all process instance IDs
        const messageElement = successBanner.querySelector('.success-message') || successBanner;
        const baseMessage = 'Ihre Bestellungen wurden erfolgreich übermittelt!';
        
        // Build list of environments and their process IDs
        const envDetails = results
            .filter(r => r.success)
            .map(r => `<li><strong>${r.environment}:</strong> ${r.processId}</li>`)
            .join('');
        
        if (SIMULATION_MODE) {
            messageElement.innerHTML = `
                <strong>${baseMessage}</strong><br>
                <span style="font-size: 0.9em; opacity: 0.9;">
                    Simulation Mode - Erstellte Subscriptions:
                </span>
                <ul style="margin-top: 0.5em; margin-left: 1em;">
                    ${envDetails}
                </ul>
            `;
        } else {
            messageElement.innerHTML = `
                <strong>${baseMessage}</strong><br>
                <span style="font-size: 0.9em; opacity: 0.9;">
                    Erstellte Subscriptions:
                </span>
                <ul style="margin-top: 0.5em; margin-left: 1em;">
                    ${envDetails}
                </ul>
            `;
        }
        
        // Show success banner
        successBanner.classList.add('show');
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });

        // Reset form after 4 seconds
        setTimeout(() => {
            form.reset();
            submitButton.disabled = false;
            successBanner.classList.remove('show');
        }, 4000);
    }
    
    // Helper function to read cookies
    function getCookie(name) {
        const nameEQ = name + '=';
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            cookie = cookie.trim();
            if (cookie.indexOf(nameEQ) === 0) {
                return cookie.substring(nameEQ.length);
            }
        }
        return '';
    }
});
