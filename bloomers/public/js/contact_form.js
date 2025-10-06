(function() {
    'use strict';
    
    // Wait for DOM to be ready
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initContactForm);
    } else {
        initContactForm();
    }
    
    function initContactForm() {
        const contactForm = document.getElementById('contact-form');
        
        if (!contactForm) {
            return;
        }
        
        contactForm.addEventListener('submit', handleSubmit);
    }
    
    function handleSubmit(e) {
        e.preventDefault();
        
        const contactForm = e.target;
        
        // Get form values
        const nameInput = document.getElementById('name');
        const emailInput = document.getElementById('email');
        const subjectInput = document.getElementById('subject');
        const messageInput = document.getElementById('message');
        
        const name = nameInput.value.trim();
        const email = emailInput.value.trim();
        const subject = subjectInput.value.trim();
        const message = messageInput.value.trim();
        
        // Validate fields
        if (!name || !email || !subject || !message) {
            showMessage('Please fill in all fields.', 'error', contactForm);
            return;
        }
        
        // Basic email validation
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(email)) {
            showMessage('Please enter a valid email address.', 'error', contactForm);
            return;
        }
        
        // Get submit button
        const submitBtn = contactForm.querySelector('button[type="submit"]');
        const originalBtnText = submitBtn.textContent;
        
        // Disable submit button and show loading state
        submitBtn.disabled = true;
        submitBtn.textContent = 'Sending...';
        
        // Get CSRF token from meta tag or cookie
        const csrfToken = getCSRFToken();
        console.log('CSRF Token:', csrfToken);
        
        // Prepare request data as URL-encoded form data (standard JavaScript)
        var formDataParts = [];
        formDataParts.push('name=' + encodeURIComponent(name));
        formDataParts.push('email=' + encodeURIComponent(email));
        formDataParts.push('subject=' + encodeURIComponent(subject));
        formDataParts.push('message=' + encodeURIComponent(message));
        var formDataString = formDataParts.join('&');
        
        console.log('Sending form data:', {
            name: name,
            email: email,
            subject: subject,
            message: message
        });
        console.log('Encoded form data string:', formDataString);
        
        // Submit form via XMLHttpRequest for better compatibility
        const xhr = new XMLHttpRequest();
        xhr.open('POST', '/api/method/bloomers.bloomers_land_school.api.contact_form.submit_contact_form', true);
        xhr.setRequestHeader('Content-Type', 'application/x-www-form-urlencoded');
        xhr.setRequestHeader('Accept', 'application/json');
        
        if (csrfToken) {
            xhr.setRequestHeader('X-Frappe-CSRF-Token', csrfToken);
        }
        
        xhr.onload = function() {
            // Re-enable submit button
            submitBtn.disabled = false;
            submitBtn.textContent = originalBtnText;
            
            console.log('XHR Response received');
            console.log('Status:', xhr.status);
            console.log('Status Text:', xhr.statusText);
            console.log('Raw Response:', xhr.responseText);
            
            var response = null;
            var errorMessage = 'An error occurred. Please try again or contact us directly via email.';
            
            try {
                response = JSON.parse(xhr.responseText);
                console.log('Parsed Response:', response);
            } catch (parseError) {
                console.error('Error parsing JSON response:', parseError);
                showMessage('Server returned an invalid response. Please try again.', 'error', contactForm);
                return;
            }
            
            if (xhr.status >= 200 && xhr.status < 300) {
                // Success response
                var result = response.message || response;
                
                if (result && result.success) {
                    var successMsg = result.message || 'Thank you for contacting us!';
                    showMessage(successMsg, 'success', contactForm);
                    // Reset form
                    nameInput.value = '';
                    emailInput.value = '';
                    subjectInput.value = '';
                    messageInput.value = '';
                } else if (result && result.message) {
                    showMessage(result.message, 'error', contactForm);
                } else {
                    showMessage('An error occurred. Please try again.', 'error', contactForm);
                }
            } else {
                // Handle error responses (400, 403, 500, etc.)
                console.error('Error response received');
                
                if (response) {
                    if (response.exception) {
                        console.error('Server exception:', response.exception);
                        errorMessage = 'Server error. Please try again later.';
                    } else if (response._server_messages) {
                        console.error('Server messages:', response._server_messages);
                        try {
                            var messages = JSON.parse(response._server_messages);
                            if (messages && messages.length > 0) {
                                var firstMsg = JSON.parse(messages[0]);
                                if (firstMsg && firstMsg.message) {
                                    errorMessage = firstMsg.message;
                                }
                            }
                        } catch (msgError) {
                            console.error('Error parsing server messages:', msgError);
                        }
                    } else if (response.message) {
                        if (typeof response.message === 'string') {
                            errorMessage = response.message;
                        } else if (response.message.message) {
                            errorMessage = response.message.message;
                        }
                    }
                    
                    // Check for CSRF errors
                    if (xhr.status === 403 || (response.exc && response.exc.indexOf('CSRF') > -1)) {
                        errorMessage = 'Security verification failed. Please refresh the page and try again.';
                    }
                }
                
                console.error('Final error message:', errorMessage);
                showMessage(errorMessage, 'error', contactForm);
            }
        };
        
        xhr.onerror = function() {
            // Re-enable submit button
            submitBtn.disabled = false;
            submitBtn.textContent = originalBtnText;
            
            console.error('Network error');
            showMessage('An error occurred. Please try again or contact us directly via email.', 'error', contactForm);
        };
        
        xhr.send(formDataString);
    }
    
    function getCSRFToken() {
        var token = null;
        
        // Try to get CSRF token from meta tag
        var metaTag = document.querySelector('meta[name="csrf-token"]');
        if (metaTag) {
            token = metaTag.getAttribute('content');
            if (token) {
                console.log('CSRF token found in meta tag');
                return token;
            }
        }
        
        // Try alternate meta tag name
        metaTag = document.querySelector('meta[name="csrf_token"]');
        if (metaTag) {
            token = metaTag.getAttribute('content');
            if (token) {
                console.log('CSRF token found in csrf_token meta tag');
                return token;
            }
        }
        
        // Try to get from cookie
        var cookies = document.cookie.split(';');
        for (var i = 0; i < cookies.length; i++) {
            var cookie = cookies[i].trim();
            if (cookie.indexOf('csrf_token=') === 0) {
                token = cookie.substring('csrf_token='.length);
                console.log('CSRF token found in cookie');
                return token;
            }
        }
        
        console.warn('No CSRF token found!');
        return null;
    }
    
    function showMessage(message, type, formElement) {
        // Remove any existing message
        const existingMessage = document.getElementById('form-message');
        if (existingMessage && existingMessage.parentNode) {
            existingMessage.parentNode.removeChild(existingMessage);
        }
        
        // Create message element
        const messageDiv = document.createElement('div');
        messageDiv.id = 'form-message';
        messageDiv.className = 'alert alert-' + (type === 'success' ? 'success' : 'danger') + ' alert-dismissible fade show';
        messageDiv.setAttribute('role', 'alert');
        
        // Create message text
        const messageText = document.createTextNode(message);
        messageDiv.appendChild(messageText);
        
        // Create close button
        const closeBtn = document.createElement('button');
        closeBtn.type = 'button';
        closeBtn.className = 'btn-close';
        closeBtn.setAttribute('data-bs-dismiss', 'alert');
        closeBtn.setAttribute('aria-label', 'Close');
        closeBtn.onclick = function() {
            if (messageDiv && messageDiv.parentNode) {
                messageDiv.parentNode.removeChild(messageDiv);
            }
        };
        messageDiv.appendChild(closeBtn);
        
        // Insert message before the form
        formElement.parentNode.insertBefore(messageDiv, formElement);
        
        // Scroll to message
        messageDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        
        // Auto-remove success messages after 5 seconds
        if (type === 'success') {
            setTimeout(function() {
                if (messageDiv && messageDiv.parentNode) {
                    messageDiv.parentNode.removeChild(messageDiv);
                }
            }, 5000);
        }
    }
})();

