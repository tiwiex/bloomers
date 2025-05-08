document.addEventListener('DOMContentLoaded', function() {
    console.log('AI Interaction script loaded');
    
    // Load user's interaction history
    loadInteractionHistory();
    
    // Handle form submission
    document.getElementById('submit-btn').addEventListener('click', function() {
        const interactionType = document.getElementById('interaction-type').value;
        const prompt = document.getElementById('prompt').value;
        
        console.log('Submitting interaction:', interactionType, prompt);
        
        if (!prompt) {
            alert('Please enter a prompt.');
            return;
        }
        
        // Disable the submit button and show loading state
        const submitBtn = document.getElementById('submit-btn');
        submitBtn.disabled = true;
        submitBtn.textContent = 'Submitting...';
        
        // Get the CSRF token from the meta tag
        const csrfToken = document.querySelector('meta[name=csrf-token]')?.getAttribute('content');
        console.log('CSRF Token:', csrfToken);
        
        // Create a new AI interaction using XMLHttpRequest (more compatible with Frappe)
        const xhr = new XMLHttpRequest();
        xhr.open('POST', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.create_interaction', true);
        xhr.setRequestHeader('Content-Type', 'application/x-www-form-urlencoded');
        if (csrfToken) {
            xhr.setRequestHeader('X-Frappe-CSRF-Token', csrfToken);
        }
        
        xhr.onload = function() {
            // Re-enable the submit button
            submitBtn.disabled = false;
            submitBtn.textContent = 'Submit';
            
            if (xhr.status === 200) {
                try {
                    const response = JSON.parse(xhr.responseText);
                    console.log('Response data:', response);
                    
                    if (response.message) {
                        const interaction = response.message;
                        
                        // If this is a quiz, display it as a quiz
                        if (interaction.interaction_type === "Quiz") {
                            displayQuiz(interaction);
                        } else {
                            // Display the AI response
                            document.getElementById('response-text').innerHTML = formatResponse(interaction.response);
                            document.querySelector('.response-container').style.display = 'block';
                        }
                        
                        // Clear the prompt
                        document.getElementById('prompt').value = '';
                        
                        // Reload the interaction history
                        loadInteractionHistory();
                    } else {
                        console.error('Error in response:', response);
                        alert('An error occurred while creating the interaction.');
                    }
                } catch (e) {
                    console.error('Error parsing response:', e);
                    alert('An error occurred while creating the interaction.');
                }
            } else {
                console.error('Request failed with status:', xhr.status);
                console.error('Response:', xhr.responseText);
                alert('An error occurred while creating the interaction.');
            }
        };
        
        xhr.onerror = function() {
            console.error('Request error');
            submitBtn.disabled = false;
            submitBtn.textContent = 'Submit';
            alert('An error occurred while creating the interaction.');
        };
        
        // Format the data as form data
        const formData = `interaction_type=${encodeURIComponent(interactionType)}&prompt=${encodeURIComponent(prompt)}`;
        console.log('Sending form data:', formData);
        
        xhr.send(formData);
    });
    
    // Handle Bloomers Settings check
    const checkBloomersSettingsBtn = document.getElementById('check-bloomers-settings-btn');
    if (checkBloomersSettingsBtn) {
        checkBloomersSettingsBtn.addEventListener('click', function() {
            checkBloomersSettings();
        });
    } else {
        console.error('Check Bloomers Settings button not found');
    }
    
    // Handle OpenAI API simple test
    const testOpenAISimpleBtn = document.getElementById('test-openai-simple-btn');
    if (testOpenAISimpleBtn) {
        testOpenAISimpleBtn.addEventListener('click', function() {
            testOpenAISimple();
        });
    } else {
        console.error('Test OpenAI Simple button not found');
    }
    
    // Handle OpenAI API test
    const testOpenAIAPIBtn = document.getElementById('test-openai-api-btn');
    if (testOpenAIAPIBtn) {
        testOpenAIAPIBtn.addEventListener('click', function() {
            testOpenAIAPI();
        });
    } else {
        console.error('Test OpenAI API button not found');
    }
    
    // Handle Hugging Face API simple test
    const testHuggingFaceSimpleBtn = document.getElementById('test-huggingface-simple-btn');
    if (testHuggingFaceSimpleBtn) {
        testHuggingFaceSimpleBtn.addEventListener('click', function() {
            testHuggingFaceSimple();
        });
    } else {
        console.error('Test Hugging Face Simple button not found');
    }
    
    // Handle Hugging Face API minimal test
    const testHuggingFaceMinimalBtn = document.getElementById('test-huggingface-minimal-btn');
    if (testHuggingFaceMinimalBtn) {
        testHuggingFaceMinimalBtn.addEventListener('click', function() {
            testHuggingFaceMinimal();
        });
    } else {
        console.error('Test Hugging Face Minimal button not found');
    }
    
    // Handle Hugging Face API urllib test
    const testHuggingFaceUrllibBtn = document.getElementById('test-huggingface-urllib-btn');
    if (testHuggingFaceUrllibBtn) {
        testHuggingFaceUrllibBtn.addEventListener('click', function() {
            testHuggingFaceUrllib();
        });
    } else {
        console.error('Test Hugging Face urllib button not found');
    }
    
    // Handle Hugging Face API test
    const testHuggingFaceAPIBtn = document.getElementById('test-huggingface-api-btn');
    if (testHuggingFaceAPIBtn) {
        testHuggingFaceAPIBtn.addEventListener('click', function() {
            testHuggingFaceAPI();
        });
    } else {
        console.error('Test Hugging Face API button not found');
    }
    
    // Handle Local Story Generator test
    const testLocalStoryBtn = document.getElementById('test-local-story-btn');
    if (testLocalStoryBtn) {
        testLocalStoryBtn.addEventListener('click', function() {
            testLocalStoryGenerator();
        });
    } else {
        console.error('Test Local Story Generator button not found');
    }
    
    // Handle Populate Stories
    const populateStoriesBtn = document.getElementById('populate-stories-btn');
    if (populateStoriesBtn) {
        populateStoriesBtn.addEventListener('click', function() {
            populateStories();
        });
    } else {
        console.error('Populate Stories button not found');
    }
    
    // Handle API key verification
    document.getElementById('verify-api-btn').addEventListener('click', function() {
        verifyDeepSeekApiKey();
    });
    
    // Handle models check
    document.getElementById('check-models-btn').addEventListener('click', function() {
        checkDeepSeekModels();
    });
    
    // Handle models test
    document.getElementById('test-models-btn').addEventListener('click', function() {
        testDeepSeekModels();
    });
    
    // Handle free tier models test
    document.getElementById('test-free-tier-models-btn').addEventListener('click', function() {
        testDeepSeekFreeTierModels();
    });
    
    // Handle usage check
    document.getElementById('check-usage-btn').addEventListener('click', function() {
        checkDeepSeekUsage();
    });
    
    // Handle key format check
    document.getElementById('check-key-format-btn').addEventListener('click', function() {
        checkDeepSeekKeyFormat();
    });
    
    // Handle account check
    document.getElementById('check-account-btn').addEventListener('click', function() {
        checkDeepSeekAccount();
    });
    
    // Handle settings check
    document.getElementById('check-settings-btn').addEventListener('click', function() {
        checkDeepSeekKeyInSettings();
    });
});

function loadInteractionHistory() {
    console.log('Loading interaction history');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.get_user_interactions', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const data = JSON.parse(xhr.responseText);
                console.log('History data:', data);
                
                const historyList = document.getElementById('history-list');
                
                if (data.message && data.message.length > 0) {
                    // Clear the history list
                    historyList.innerHTML = '';
                    
                    // Add each interaction to the history list
                    data.message.forEach(function(interaction) {
                        const interactionDiv = document.createElement('div');
                        interactionDiv.className = 'interaction-item';
                        
                        const timestamp = new Date(interaction.timestamp);
                        const formattedDate = timestamp.toLocaleDateString() + ' ' + timestamp.toLocaleTimeString();
                        
                        let responseHtml = '';
                        
                        if (interaction.interaction_type === "Quiz") {
                            responseHtml = `
                                <div class="quiz-preview">
                                    <p>Quiz generated. <a href="#" class="take-quiz-btn" data-interaction-id="${interaction.name}">Take Quiz</a></p>
                                </div>
                            `;
                        } else {
                            responseHtml = `<div class="interaction-response">${formatResponse(interaction.response)}</div>`;
                        }
                        
                        interactionDiv.innerHTML = `
                            <div class="interaction-header">
                                <span class="interaction-type">${interaction.interaction_type}</span>
                                <span class="interaction-date">${formattedDate}</span>
                            </div>
                            <div class="interaction-prompt">${interaction.prompt}</div>
                            ${responseHtml}
                        `;
                        
                        historyList.appendChild(interactionDiv);
                    });
                    
                    // Add event listeners to the "Take Quiz" buttons
                    document.querySelectorAll('.take-quiz-btn').forEach(function(btn) {
                        btn.addEventListener('click', function(e) {
                            e.preventDefault();
                            const interactionId = this.dataset.interactionId;
                            displayQuizFromHistory(interactionId);
                        });
                    });
                } else {
                    historyList.innerHTML = '<p>No interaction history found.</p>';
                }
            } catch (e) {
                console.error('Error parsing history response:', e);
                document.getElementById('history-list').innerHTML = '<p>Error loading interaction history.</p>';
            }
        } else {
            console.error('History request failed with status:', xhr.status);
            document.getElementById('history-list').innerHTML = '<p>Error loading interaction history.</p>';
        }
    };
    
    xhr.onerror = function() {
        console.error('History request error');
        document.getElementById('history-list').innerHTML = '<p>Error loading interaction history.</p>';
    };
    
    xhr.send();
}

function formatResponse(response) {
    // Convert line breaks to <br> tags
    return response.replace(/\n/g, '<br>');
}

function displayQuiz(interaction) {
    // Parse the quiz from the interaction response
    const xhr = new XMLHttpRequest();
    xhr.open('GET', `/api/method/bloomers.bloomers_land_school.api.ai_interaction.parse_quiz?interaction_id=${interaction.name}`, true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const data = JSON.parse(xhr.responseText);
                
                if (data.message) {
                    const quiz = data.message;
                    
                    // Create the quiz HTML
                    let quizHtml = `
                        <h3>Quiz: ${interaction.prompt}</h3>
                        <form id="quiz-form" data-interaction-id="${interaction.name}">
                    `;
                    
                    quiz.questions.forEach(function(question) {
                        quizHtml += `
                            <div class="quiz-question">
                                <p><strong>${question.number}. ${question.text}</strong></p>
                        `;
                        
                        question.options.forEach(function(option) {
                            quizHtml += `
                                <label>
                                    <input type="radio" name="question_${question.number}" value="${option.letter}">
                                    ${option.letter}) ${option.text}
                                </label><br>
                            `;
                        });
                        
                        quizHtml += `</div>`;
                    });
                    
                    quizHtml += `
                        <button type="submit" class="quiz-submit-btn">Submit Answers</button>
                        </form>
                    `;
                    
                    // Display the quiz
                    document.getElementById('response-text').innerHTML = quizHtml;
                    document.querySelector('.response-container').style.display = 'block';
                    
                    // Add event listener to the quiz form
                    document.getElementById('quiz-form').addEventListener('submit', function(e) {
                        e.preventDefault();
                        submitQuizAnswers(this);
                    });
                } else {
                    alert('An error occurred while parsing the quiz.');
                }
            } catch (e) {
                console.error('Error parsing quiz response:', e);
                alert('An error occurred while parsing the quiz.');
            }
        } else {
            console.error('Quiz request failed with status:', xhr.status);
            alert('An error occurred while parsing the quiz.');
        }
    };
    
    xhr.onerror = function() {
        console.error('Quiz request error');
        alert('An error occurred while parsing the quiz.');
    };
    
    xhr.send();
}

function displayQuizFromHistory(interactionId) {
    const xhr = new XMLHttpRequest();
    xhr.open('GET', `/api/method/frappe.client.get?doctype=AI%20Interaction&name=${interactionId}`, true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const data = JSON.parse(xhr.responseText);
                
                if (data.message) {
                    displayQuiz(data.message);
                } else {
                    alert('An error occurred while retrieving the quiz.');
                }
            } catch (e) {
                console.error('Error parsing quiz history response:', e);
                alert('An error occurred while retrieving the quiz.');
            }
        } else {
            console.error('Quiz history request failed with status:', xhr.status);
            alert('An error occurred while retrieving the quiz.');
        }
    };
    
    xhr.onerror = function() {
        console.error('Quiz history request error');
        alert('An error occurred while retrieving the quiz.');
    };
    
    xhr.send();
}

function submitQuizAnswers(form) {
    const interactionId = form.dataset.interactionId;
    const answers = {};
    
    // Collect the answers
    form.querySelectorAll('input[type="radio"]:checked').forEach(function(radio) {
        const questionNumber = radio.name.replace('question_', '');
        answers[questionNumber] = radio.value;
    });
    
    // Get the CSRF token from the meta tag
    const csrfToken = document.querySelector('meta[name=csrf-token]')?.getAttribute('content');
    
    // Submit the answers
    const xhr = new XMLHttpRequest();
    xhr.open('POST', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.submit_quiz_answers', true);
    xhr.setRequestHeader('Content-Type', 'application/x-www-form-urlencoded');
    if (csrfToken) {
        xhr.setRequestHeader('X-Frappe-CSRF-Token', csrfToken);
    }
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const data = JSON.parse(xhr.responseText);
                
                if (data.message) {
                    const result = data.message;
                    
                    // Display the result
                    let resultHtml = `
                        <div class="quiz-result">
                            <h3>Quiz Results</h3>
                            <p>You got ${result.correct_answers} out of ${result.total_questions} questions correct (${result.score_percentage.toFixed(2)}%).</p>
                        </div>
                    `;
                    
                    // Append the result to the quiz
                    form.insertAdjacentHTML('afterend', resultHtml);
                    
                    // Disable the submit button
                    form.querySelector('.quiz-submit-btn').disabled = true;
                } else {
                    alert('An error occurred while submitting your answers.');
                }
            } catch (e) {
                console.error('Error parsing submit response:', e);
                alert('An error occurred while submitting your answers.');
            }
        } else {
            console.error('Submit request failed with status:', xhr.status);
            alert('An error occurred while submitting your answers.');
        }
    };
    
    xhr.onerror = function() {
        console.error('Submit request error');
        alert('An error occurred while submitting your answers.');
    };
    
    // Format the data as form data
    const formData = `interaction_id=${encodeURIComponent(interactionId)}&answers=${encodeURIComponent(JSON.stringify(answers))}`;
    
    xhr.send(formData);
}

function verifyDeepSeekApiKey() {
    console.log('Verifying DeepSeek API key');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.verify_deepseek_api_key', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('API Key Verification Result:', response.message);
                alert('API Key Verification Result:\n\n' + JSON.stringify(response.message, null, 2));
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error verifying API key');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error verifying API key');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error verifying API key');
    };
    
    xhr.send();
}

function checkDeepSeekKeyInSettings() {
    console.log('Checking DeepSeek key in settings');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.check_deepseek_key_in_settings', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('DeepSeek Key Check Results:', response.message);
                alert('DeepSeek Key Check Results:\n\n' + JSON.stringify(response.message, null, 2));
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error checking DeepSeek key in settings');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error checking DeepSeek key in settings');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error checking DeepSeek key in settings');
    };
    
    xhr.send();
}

function checkDeepSeekModels() {
    console.log('Checking DeepSeek models');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.check_deepseek_models', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('DeepSeek Models Check Result:', response.message);
                alert('DeepSeek Models Check Result:\n\n' + JSON.stringify(response.message, null, 2));
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error checking DeepSeek models');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error checking DeepSeek models');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error checking DeepSeek models');
    };
    
    xhr.send();
}

function checkDeepSeekAccount() {
    console.log('Checking DeepSeek account');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.check_deepseek_account', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('DeepSeek Account Check Result:', response.message);
                alert('DeepSeek Account Check Result:\n\n' + JSON.stringify(response.message, null, 2));
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error checking DeepSeek account');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error checking DeepSeek account');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error checking DeepSeek account');
    };
    
    xhr.send();
}

function testDeepSeekModels() {
    console.log('Testing DeepSeek with specific models');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_deepseek_with_specific_models', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('DeepSeek Models Test Result:', response.message);
                alert('DeepSeek Models Test Result:\n\n' + JSON.stringify(response.message, null, 2));
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error testing DeepSeek models');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error testing DeepSeek models');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing DeepSeek models');
    };
    
    xhr.send();
}

function checkDeepSeekKeyFormat() {
    console.log('Checking DeepSeek API key format');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.check_deepseek_api_key_format', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('DeepSeek API Key Format Check Result:', response.message);
                alert('DeepSeek API Key Format Check Result:\n\n' + JSON.stringify(response.message, null, 2));
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error checking DeepSeek API key format');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error checking DeepSeek API key format');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error checking DeepSeek API key format');
    };
    
    xhr.send();
}

function testDeepSeekFreeTierModels() {
    console.log('Testing DeepSeek free tier models');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_deepseek_free_tier_models', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('DeepSeek Free Tier Models Test Result:', response.message);
                alert('DeepSeek Free Tier Models Test Result:\n\n' + JSON.stringify(response.message, null, 2));
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error testing DeepSeek free tier models');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error testing DeepSeek free tier models');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing DeepSeek free tier models');
    };
    
    xhr.send();
}

function checkDeepSeekUsage() {
    console.log('Checking DeepSeek usage');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.check_deepseek_usage', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('DeepSeek Usage Check Result:', response.message);
                alert('DeepSeek Usage Check Result:\n\n' + JSON.stringify(response.message, null, 2));
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error checking DeepSeek usage');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error checking DeepSeek usage');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error checking DeepSeek usage');
    };
    
    xhr.send();
}

function checkBloomersSettings() {
    console.log('Checking Bloomers Settings');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.check_bloomers_settings', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const response = JSON.parse(xhr.responseText);
                console.log('Bloomers Settings Check Result:', response.message);
                
                // Create a formatted message for the alert
                let message = `Status: ${response.success ? 'Success' : 'Failed'}\n`;
                message += `Message: ${response.message}\n\n`;
                
                if (response.details) {
                    message += 'Details:\n';
                    message += `- OpenAI API Key Field: ${response.details.has_openai_field ? 'Exists' : 'Missing'}\n`;
                    message += `- DeepSeek API Key Field: ${response.details.has_deepseek_field ? 'Exists' : 'Missing'}\n`;
                    message += `- OpenAI API Key: ${response.details.openai_key_set ? 'Set' : 'Not Set'}\n`;
                    message += `- DeepSeek API Key: ${response.details.deepseek_key_set ? 'Set' : 'Not Set'}\n`;
                    message += `- Available Fields: ${response.details.fields.join(', ')}\n`;
                }
                
                if (response.recommendation) {
                    message += `\nRecommendation: ${response.recommendation}`;
                }
                
                alert(message);
            } catch (e) {
                console.error('Error parsing response:', e);
                alert('Error checking Bloomers Settings');
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            alert('Error checking Bloomers Settings');
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error checking Bloomers Settings');
    };
    
    xhr.send();
}

function testOpenAIAPI() {
    console.log('Testing OpenAI API');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_openai_api', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const responseText = xhr.responseText;
                console.log('Raw response:', responseText);
                
                const response = JSON.parse(responseText);
                console.log('Parsed response:', response);
                
                // Extract the actual data from the Frappe API response format
                const data = response.message || response;
                console.log('Extracted data:', data);
                
                // Create a formatted message for the alert
                let message = `Status: ${data.success ? 'Success' : 'Failed'}\n`;
                message += `Message: ${data.message || 'No message provided'}\n\n`;
                
                if (data.results) {
                    message += 'Results:\n\n';
                    
                    for (const model in data.results) {
                        const result = data.results[model];
                        message += `Model: ${model}\n`;
                        message += `Success: ${result.success ? 'Yes' : 'No'}\n`;
                        
                        if (result.success) {
                            message += `Content: ${result.content}\n`;
                            message += `Tokens Used: ${result.tokens_used}\n`;
                        } else {
                            message += `Error: ${result.error || 'Unknown error'}\n`;
                            if (result.status_code) {
                                message += `Status Code: ${result.status_code}\n`;
                            }
                        }
                        
                        message += '\n';
                    }
                }
                
                alert(message);
            } catch (e) {
                console.error('Error parsing response:', e);
                console.error('Response text:', xhr.responseText);
                alert('Error testing OpenAI API: ' + e.message);
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            console.error('Response text:', xhr.responseText);
            alert('Error testing OpenAI API: Request failed with status ' + xhr.status);
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing OpenAI API: Network error');
    };
    
    xhr.send();
}

function testOpenAISimple() {
    console.log('Testing OpenAI API (Simple)');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_openai_simple', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const responseText = xhr.responseText;
                console.log('Raw response:', responseText);
                
                const response = JSON.parse(responseText);
                console.log('Parsed response:', response);
                
                // Extract the actual data from the Frappe API response format
                const data = response.message || response;
                console.log('Extracted data:', data);
                
                // Create a formatted message for the alert
                let message = `Status: ${data.success ? 'Success' : 'Failed'}\n`;
                message += `Message: ${data.message || 'No message provided'}\n\n`;
                
                if (data.success) {
                    message += `Model: ${data.model}\n`;
                    message += `Content: ${data.content}\n`;
                    message += `Tokens Used: ${data.tokens_used}\n`;
                } else {
                    message += `Error: ${data.error || 'Unknown error'}\n`;
                    if (data.status_code) {
                        message += `Status Code: ${data.status_code}\n`;
                    }
                    if (data.response_text) {
                        message += `Response Text: ${data.response_text}\n`;
                    }
                }
                
                alert(message);
            } catch (e) {
                console.error('Error parsing response:', e);
                console.error('Response text:', xhr.responseText);
                alert('Error testing OpenAI API: ' + e.message);
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            console.error('Response text:', xhr.responseText);
            alert('Error testing OpenAI API: Request failed with status ' + xhr.status);
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing OpenAI API: Network error');
    };
    
    xhr.send();
}

function testHuggingFaceAPI() {
    console.log('Testing Hugging Face API');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_huggingface_api', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const responseText = xhr.responseText;
                console.log('Raw response:', responseText);
                
                const response = JSON.parse(responseText);
                console.log('Parsed response:', response);
                
                // Extract the actual data from the Frappe API response format
                const data = response.message || response;
                console.log('Extracted data:', data);
                
                // Create a formatted message for the alert
                let message = `Status: ${data.success ? 'Success' : 'Failed'}\n`;
                message += `Message: ${data.message || 'No message provided'}\n\n`;
                
                if (data.results) {
                    message += 'Results:\n\n';
                    
                    for (const model in data.results) {
                        const result = data.results[model];
                        message += `Model: ${model}\n`;
                        message += `Success: ${result.success ? 'Yes' : 'No'}\n`;
                        
                        if (result.success) {
                            message += `Content: ${result.content}\n`;
                        } else {
                            message += `Error: ${result.error || 'Unknown error'}\n`;
                            if (result.status_code) {
                                message += `Status Code: ${result.status_code}\n`;
                            }
                        }
                        
                        message += '\n';
                    }
                }
                
                alert(message);
            } catch (e) {
                console.error('Error parsing response:', e);
                console.error('Response text:', xhr.responseText);
                alert('Error testing Hugging Face API: ' + e.message);
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            console.error('Response text:', xhr.responseText);
            alert('Error testing Hugging Face API: Request failed with status ' + xhr.status);
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing Hugging Face API: Network error');
    };
    
    xhr.send();
}

function testHuggingFaceSimple() {
    console.log('Testing Hugging Face API (Simple)');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_huggingface_simple', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const responseText = xhr.responseText;
                console.log('Raw response:', responseText);
                
                const response = JSON.parse(responseText);
                console.log('Parsed response:', response);
                
                // Extract the actual data from the Frappe API response format
                const data = response.message || response;
                console.log('Extracted data:', data);
                
                // Create a formatted message for the alert
                let message = `Status: ${data.success ? 'Success' : 'Failed'}\n`;
                message += `Message: ${data.message || 'No message provided'}\n\n`;
                
                if (data.success) {
                    message += `Model: ${data.model}\n`;
                    message += `Content: ${data.content}\n`;
                } else {
                    message += `Error: ${data.error || 'Unknown error'}\n`;
                    if (data.status_code) {
                        message += `Status Code: ${data.status_code}\n`;
                    }
                    if (data.response_text) {
                        message += `Response Text: ${data.response_text}\n`;
                    }
                }
                
                alert(message);
            } catch (e) {
                console.error('Error parsing response:', e);
                console.error('Response text:', xhr.responseText);
                alert('Error testing Hugging Face API: ' + e.message);
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            console.error('Response text:', xhr.responseText);
            alert('Error testing Hugging Face API: Request failed with status ' + xhr.status);
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing Hugging Face API: Network error');
    };
    
    xhr.send();
}

function testHuggingFaceMinimal() {
    console.log('Testing Hugging Face API (Minimal)');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_huggingface_minimal', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const responseText = xhr.responseText;
                console.log('Raw response:', responseText);
                
                const response = JSON.parse(responseText);
                console.log('Parsed response:', response);
                
                // Extract the actual data from the Frappe API response format
                const data = response.message || response;
                console.log('Extracted data:', data);
                
                // Create a formatted message for the alert
                let message = `Status: ${data.success ? 'Success' : 'Failed'}\n`;
                message += `Message: ${data.message || 'No message provided'}\n\n`;
                message += `Model: ${data.model}\n`;
                message += `Prompt: ${data.prompt}\n`;
                message += `Status Code: ${data.status_code}\n`;
                message += `Response Text: ${data.response_text || 'No response text'}\n`;
                
                alert(message);
            } catch (e) {
                console.error('Error parsing response:', e);
                console.error('Response text:', xhr.responseText);
                alert('Error testing Hugging Face API: ' + e.message);
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            console.error('Response text:', xhr.responseText);
            alert('Error testing Hugging Face API: Request failed with status ' + xhr.status);
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing Hugging Face API: Network error');
    };
    
    xhr.send();
}

function testHuggingFaceUrllib() {
    console.log('Testing Hugging Face API (urllib)');
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', '/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_huggingface_urllib', true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const responseText = xhr.responseText;
                console.log('Raw response:', responseText);
                
                const response = JSON.parse(responseText);
                console.log('Parsed response:', response);
                
                // Extract the actual data from the Frappe API response format
                const data = response.message || response;
                console.log('Extracted data:', data);
                
                // Create a formatted message for the alert
                let message = `Status: ${data.success ? 'Success' : 'Failed'}\n`;
                message += `Message: ${data.message || 'No message provided'}\n\n`;
                message += `Model: ${data.model}\n`;
                
                if (data.prompt) {
                    message += `Prompt: ${data.prompt}\n`;
                }
                
                if (data.status_code) {
                    message += `Status Code: ${data.status_code}\n`;
                }
                
                if (data.error) {
                    message += `Error: ${data.error}\n`;
                }
                
                if (data.response_text) {
                    message += `Response Text: ${data.response_text}\n`;
                }
                
                alert(message);
            } catch (e) {
                console.error('Error parsing response:', e);
                console.error('Response text:', xhr.responseText);
                alert('Error testing Hugging Face API: ' + e.message);
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            console.error('Response text:', xhr.responseText);
            alert('Error testing Hugging Face API: Request failed with status ' + xhr.status);
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing Hugging Face API: Network error');
    };
    
    xhr.send();
}

function testLocalStoryGenerator() {
    console.log('Testing Local Story Generator');
    
    // Get the topic from the input field
    const topicInput = document.getElementById('topic-input');
    const topic = topicInput && topicInput.value.trim() ? topicInput.value.trim() : 'animals';
    
    console.log('Using topic:', topic);
    
    const xhr = new XMLHttpRequest();
    xhr.open('GET', `/api/method/bloomers.bloomers_land_school.api.ai_interaction.test_local_story_generator?topic=${encodeURIComponent(topic)}`, true);
    
    xhr.onload = function() {
        if (xhr.status === 200) {
            try {
                const responseText = xhr.responseText;
                console.log('Raw response:', responseText);
                
                const response = JSON.parse(responseText);
                console.log('Parsed response:', response);
                
                // Extract the actual data from the Frappe API response format
                const data = response.message || response;
                console.log('Extracted data:', data);
                
                if (data.success) {
                    // Display the story in the result container
                    const resultContainer = document.getElementById('result-container');
                    if (resultContainer) {
                        resultContainer.innerHTML = `
                            <h3>Story about "${data.topic}"</h3>
                            <div class="story-content">${data.story.replace(/\n/g, '<br>')}</div>
                        `;
                    } else {
                        alert(`Story about "${data.topic}" generated successfully!\n\n${data.story}`);
                    }
                } else {
                    alert(`Error: ${data.message}`);
                }
            } catch (e) {
                console.error('Error parsing response:', e);
                console.error('Response text:', xhr.responseText);
                alert('Error testing local story generator: ' + e.message);
            }
        } else {
            console.error('Request failed with status:', xhr.status);
            console.error('Response text:', xhr.responseText);
            alert('Error testing local story generator: Request failed with status ' + xhr.status);
        }
    };
    
    xhr.onerror = function() {
        console.error('Request error');
        alert('Error testing local story generator: Network error');
    };
    
    xhr.send();
}

function populateStories() {
    console.log('Populating stories');
    
    frappe.call({
        method: 'bloomers.bloomers_land_school.api.ai_interaction.populate_stories',
        callback: function(response) {
            console.log('Response:', response);
            
            if (response.message) {
                const data = response.message;
                
                if (data.success) {
                    alert('Stories populated successfully!');
                } else {
                    alert(`Error: ${data.message}`);
                }
            } else {
                alert('No response data received');
            }
        },
        error: function(xhr, textStatus, errorThrown) {
            console.error('Error:', textStatus, errorThrown);
            alert('Error populating stories: ' + errorThrown);
        }
    });
} 