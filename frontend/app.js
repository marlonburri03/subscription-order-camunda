// Azure Subscription Order Form - JavaScript

// Get API configuration
const API_BASE_URL = window.CONFIG?.API_BASE_URL || 'http://localhost:7071/api';
const SIMULATION_MODE = window.CONFIG?.SIMULATION_MODE !== undefined ? window.CONFIG.SIMULATION_MODE : true;

console.log('Frontend initialized with API URL:', API_BASE_URL);
console.log('Simulation Mode:', SIMULATION_MODE);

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
        if (!validateField('initialCostcenter', 'Bitte Kostenstelle eingeben')) {
            isValid = false;
        }

        // Validate Subscription Type
        const subscriptionType = document.querySelector('input[name="subscriptionType"]:checked');
        if (!subscriptionType) {
            showError('subscriptionType', 'Bitte Subscription-Typ auswählen');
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

    function submitForm() {
        // Show loading state
        const buttonText = submitButton.querySelector('span') || submitButton;
        const originalText = buttonText.textContent;
        submitButton.disabled = true;
        buttonText.textContent = 'Submitting...';
        
        // Collect form data
        const formData = {
            responsibleName: document.getElementById('firstResponsibleName').value,
            responsibleShortname: document.getElementById('firstResponsibleShortname').value,
            responsibleEmail: document.getElementById('firstResponsibleEmail').value,
            secondResponsibleName: document.getElementById('secondResponsibleName').value,
            secondResponsibleShortname: document.getElementById('secondResponsibleShortname').value,
            secondResponsibleEmail: document.getElementById('secondResponsibleEmail').value,
            institute: document.getElementById('institute').value,
            costCenter: document.getElementById('initialCostcenter').value,
            subscriptionType: document.querySelector('input[name="subscriptionType"]:checked').value,
            workload: document.querySelector('input[name="subscriptionType"]:checked').value === 'production' ? 'Production' : 'DevTest',
            projectName: document.getElementById('institute').value,
            projectShortname: document.getElementById('institute').value.toLowerCase().substring(0, 10),
            description: `Azure Subscription for ${document.getElementById('institute').value}`,
            environments: getSelectedEnvironments(),
            termsAgreed: document.getElementById('termsAgreed').checked
        };

        console.log('=== Azure Subscription Order ===');
        console.log('Submitting to:', `${API_BASE_URL}/start_process`);
        console.log('Form Data:', formData);
        console.log('Simulation Mode:', SIMULATION_MODE);
        console.log('================================');

        // Call Azure Function to start Camunda process
        fetch(`${API_BASE_URL}/start_process`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        })
        .then(response => {
            if (!response.ok) {
                return response.json().then(errorData => {
                    throw new Error(errorData.error || `HTTP ${response.status}: ${response.statusText}`);
                });
            }
            return response.json();
        })
        .then(data => {
            console.log('Success:', data);
            showSuccess(data.processInstanceId || 'N/A');
        })
        .catch(error => {
            console.error('Error:', error);
            showError('formErrors', `Order submission failed: ${error.message}. Please try again or contact IT support.`);
        })
        .finally(() => {
            // Reset button state
            submitButton.disabled = false;
            buttonText.textContent = originalText;
        });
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
});
