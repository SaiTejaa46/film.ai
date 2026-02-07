// Frontend JavaScript for AI Story Generator

// DOM Elements
const storyPrompt = document.getElementById('story-prompt');
const generateBtn = document.getElementById('generate-btn');
const outputSection = document.getElementById('output-section');
const storyContent = document.getElementById('story-content');
const loading = document.getElementById('loading');
const errorMessage = document.getElementById('error-message');
const errorText = document.getElementById('error-text');

// Theme Toggle
const themeToggle = document.getElementById('theme-toggle');
const themeIcon = document.getElementById('theme-icon');
const tagline = document.getElementById('tagline');
const themeText = document.getElementById('theme-text');

// Check for saved theme preference
const savedTheme = localStorage.getItem('theme');
if (savedTheme === 'light') {
    document.body.classList.add('light-theme');
    themeIcon.classList.remove('fa-moon');
    themeIcon.classList.add('fa-sun');
    tagline.textContent = 'Create beautiful stories under the rising sun';
    themeText.textContent = 'Light Theme';
}

// Toggle theme function
function toggleTheme() {
    const body = document.body;
    const isLight = body.classList.contains('light-theme');
    
    if (isLight) {
        body.classList.remove('light-theme');
        themeIcon.classList.remove('fa-sun');
        themeIcon.classList.add('fa-moon');
        tagline.textContent = 'Create beautiful stories under the night sky';
        themeText.textContent = 'Dark Theme';
        localStorage.setItem('theme', 'dark');
    } else {
        body.classList.add('light-theme');
        themeIcon.classList.remove('fa-moon');
        themeIcon.classList.add('fa-sun');
        tagline.textContent = 'Create beautiful stories under the rising sun';
        themeText.textContent = 'Light Theme';
        localStorage.setItem('theme', 'light');
    }
}

// API Configuration
// In production, this can be proxied to a serverless function.
// In local development, call the Flask backend on :5000.
const isLocalHost = (
    window.location.hostname === 'localhost' ||
    window.location.hostname === '127.0.0.1' ||
    window.location.hostname === '::1'
);

const API_BASE_URL = isLocalHost
    ? 'http://localhost:5000/api'
    : '/api';

// Set example prompts
function setExample(prompt) {
    storyPrompt.value = prompt;
    storyPrompt.focus();
}

// Show error message
function showError(message) {
    errorText.textContent = message;
    errorMessage.style.display = 'flex';
    setTimeout(() => {
        errorMessage.style.display = 'none';
    }, 5000);
}

// Show loading state
function showLoading() {
    generateBtn.disabled = true;
    generateBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generating...';
    loading.style.display = 'block';
    outputSection.style.display = 'none';
    errorMessage.style.display = 'none';
}

// Hide loading state
function hideLoading() {
    generateBtn.disabled = false;
    generateBtn.innerHTML = '<i class="fas fa-magic"></i> Generate Story';
    loading.style.display = 'none';
}

// Display story
function displayStory(story) {
    storyContent.textContent = story;
    outputSection.style.display = 'block';
    
    // Smooth scroll to story
    outputSection.scrollIntoView({ 
        behavior: 'smooth', 
        block: 'start' 
    });
}

// Generate story
async function generateStory() {
    const prompt = storyPrompt.value.trim();
    
    if (!prompt) {
        showError('Please enter a story prompt first!');
        storyPrompt.focus();
        return;
    }
    
    showLoading();
    
    try {
        const response = await fetch(`${API_BASE_URL}/generate`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                prompt: prompt
            })
        });
        
        if (!response.ok) {
            let errorData = {};
            try {
                errorData = await response.json();
            } catch (_) {
                // ignore
            }
            throw new Error(errorData.error || `Request failed (HTTP ${response.status})`);
        }
        
        const data = await response.json();
        displayStory(data.story);
        
    } catch (error) {
        console.error('Error generating story:', error);
        const msg = error && error.message ? error.message : 'Failed to generate story. Please try again.';
        showError(msg);
    } finally {
        hideLoading();
    }
}

// Copy story to clipboard
async function copyStory() {
    const story = storyContent.textContent;
    
    try {
        await navigator.clipboard.writeText(story);
        
        // Show success feedback
        const copyBtn = event.target.closest('button');
        const originalHTML = copyBtn.innerHTML;
        copyBtn.innerHTML = '<i class="fas fa-check"></i> Copied!';
        copyBtn.style.background = 'var(--success-color)';
        copyBtn.style.color = 'white';
        
        setTimeout(() => {
            copyBtn.innerHTML = originalHTML;
            copyBtn.style.background = '';
            copyBtn.style.color = '';
        }, 2000);
        
    } catch (err) {
        console.error('Failed to copy story:', err);
        showError('Failed to copy story to clipboard.');
    }
}

// Download story as text file
function downloadStory() {
    const story = storyContent.textContent;
    const prompt = storyPrompt.value.trim();
    
    // Create file content with metadata
    let fileContent = `AI Generated Story\n`;
    fileContent += `==================\n\n`;
    fileContent += `Prompt: ${prompt}\n`;
    fileContent += `Generated: ${new Date().toLocaleString()}\n\n`;
    fileContent += `Story:\n`;
    fileContent += `-----\n\n`;
    fileContent += story;
    
    // Create and download file
    const blob = new Blob([fileContent], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `story-${Date.now()}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

// Generate new story (clear current)
function regenerateStory() {
    storyPrompt.value = '';
    storyPrompt.focus();
    outputSection.style.display = 'none';
    errorMessage.style.display = 'none';
}

// Keyboard shortcuts
document.addEventListener('keydown', function(event) {
    // Ctrl/Cmd + Enter to generate story
    if ((event.ctrlKey || event.metaKey) && event.key === 'Enter') {
        event.preventDefault();
        generateStory();
    }
});

// Auto-resize textarea
storyPrompt.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = this.scrollHeight + 'px';
});

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    storyPrompt.focus();
});
