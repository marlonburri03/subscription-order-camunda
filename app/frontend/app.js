// Azure Subscription Order Form - JavaScript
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
        // Collect form data
        const formData = {
            firstResponsibleName: document.getElementById('firstResponsibleName').value,
            firstResponsibleShortname: document.getElementById('firstResponsibleShortname').value,
            firstResponsibleEmail: document.getElementById('firstResponsibleEmail').value,
            secondResponsibleName: document.getElementById('secondResponsibleName').value,
            secondResponsibleShortname: document.getElementById('secondResponsibleShortname').value,
            secondResponsibleEmail: document.getElementById('secondResponsibleEmail').value,
            institute: document.getElementById('institute').value,
            initialCostcenter: document.getElementById('initialCostcenter').value,
            subscriptionType: document.querySelector('input[name="subscriptionType"]:checked').value,
            environments: getSelectedEnvironments(),
            termsAgreed: document.getElementById('termsAgreed').checked
        };

        // Prepare Camunda payload format
        const camundaPayload = {
            variables: {
                firstResponsibleName: { value: formData.firstResponsibleName, type: "String" },
                firstResponsibleShortname: { value: formData.firstResponsibleShortname, type: "String" },
                firstResponsibleEmail: { value: formData.firstResponsibleEmail, type: "String" },
                secondResponsibleName: { value: formData.secondResponsibleName, type: "String" },
                secondResponsibleShortname: { value: formData.secondResponsibleShortname, type: "String" },
                secondResponsibleEmail: { value: formData.secondResponsibleEmail, type: "String" },
                institute: { value: formData.institute, type: "String" },
                initialCostcenter: { value: formData.initialCostcenter, type: "String" },
                subscriptionType: { value: formData.subscriptionType, type: "String" },
                environments: { value: JSON.stringify(formData.environments), type: "String" },
                termsAgreed: { value: formData.termsAgreed, type: "Boolean" }
            }
        };

        // Log to console
        console.log('=== Azure Subscription Order ===');
        console.log('Form Data:', formData);
        console.log('Camunda Payload:', camundaPayload);
        console.log('================================');

        fetch('http://camunda-dev-marlob.northeurope.azurecontainer.io:8080/engine-rest/process-definition/key/azure-subscription-order/start', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                // Add authentication headers if required
                // 'Authorization': 'Bearer YOUR_TOKEN'
            },
            body: JSON.stringify(camundaPayload)
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Network response was not ok');
            }
            return response.json();
        })
        .then(data => {
            console.log('Success:', data);
            showSuccess();
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Fehler beim Senden der Bestellung. Bitte versuchen Sie es erneut.');
        });

        // For now, show success immediately
        showSuccess();
    }

    function getSelectedEnvironments() {
        const checkboxes = document.querySelectorAll('input[name="environments"]:checked');
        return Array.from(checkboxes).map(cb => cb.value);
    }

    function showSuccess() {
        // Disable submit button
        submitButton.disabled = true;
        
        // Show success banner
        successBanner.classList.add('show');
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });

        // Reset form after 2 seconds
        setTimeout(() => {
            form.reset();
            submitButton.disabled = false;
            successBanner.classList.remove('show');
        }, 3000);
    }
});
