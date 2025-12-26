// Global variables
let currentUser = null;
let authToken = null;
const API_BASE_URL = 'http://localhost:5000';

// DOM elements
const loginForm = document.getElementById('loginForm');
const loginSection = document.getElementById('loginSection');
const dashboardSection = document.getElementById('dashboardSection');
const loginMessage = document.getElementById('loginMessage');
const userName = document.getElementById('userName');
const progressContainer = document.getElementById('progressContainer');
const recommendationsContainer = document.getElementById('recommendationsContainer');

// Event listeners
loginForm.addEventListener('submit', handleLogin);

// Login function
async function handleLogin(event) {
    event.preventDefault();
    
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Store user data and token
            currentUser = data.user;
            authToken = data.token;
            
            // Update UI
            userName.textContent = currentUser.name || currentUser.email;
            loginSection.classList.add('hidden');
            dashboardSection.classList.remove('hidden');
            
            // Load user data
            await loadUserProgress();
            await loadRecommendations();
            
            showMessage('Login successful!', 'success');
        } else {
            showMessage(data.message || 'Login failed', 'error');
        }
    } catch (error) {
        showMessage('Network error. Please try again.', 'error');
        console.error('Login error:', error);
    }
}

// Load user progress
async function loadUserProgress() {
    try {
        const response = await fetch(`${API_BASE_URL}/progress/${currentUser.email}`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const courses = await response.json();
            displayProgress(courses);
        } else {
            showMessage('Failed to load progress', 'error');
        }
    } catch (error) {
        showMessage('Error loading progress', 'error');
        console.error('Progress error:', error);
    }
}

// Load recommendations
async function loadRecommendations() {
    try {
        const response = await fetch(`${API_BASE_URL}/recommendations/${currentUser.email}`, {
            headers: {
                'Authorization': `Bearer ${authToken}`
            }
        });
        
        if (response.ok) {
            const books = await response.json();
            displayRecommendations(books);
        } else {
            showMessage('Failed to load recommendations', 'error');
        }
    } catch (error) {
        showMessage('Error loading recommendations', 'error');
        console.error('Recommendations error:', error);
    }
}

// Display progress
function displayProgress(courses) {
    if (courses.length === 0) {
        progressContainer.innerHTML = '<p>No courses found.</p>';
        return;
    }
    
    const progressHTML = courses.map(course => `
        <div class="course-item">
            <h4>${course.course}</h4>
            <div class="progress-bar">
                <div class="progress-fill" style="width: ${course.progress}%"></div>
            </div>
            <p>${course.progress}% completed</p>
        </div>
    `).join('');
    
    progressContainer.innerHTML = progressHTML;
}

// Display recommendations
function displayRecommendations(books) {
    if (books.length === 0) {
        recommendationsContainer.innerHTML = '<p>No recommendations available.</p>';
        return;
    }
    
    const recommendationsHTML = books.map(book => `
        <div class="book-item">
            <img src="${book.image || 'https://via.placeholder.com/60x80?text=No+Image'}" 
                 alt="${book.title}" 
                 class="book-image" 
                 onerror="this.src='https://via.placeholder.com/60x80?text=No+Image'">
            <div>
                <h4>${book.title}</h4>
                <p><strong>Authors:</strong> ${book.authors || 'Unknown'}</p>
            </div>
        </div>
    `).join('');
    
    recommendationsContainer.innerHTML = recommendationsHTML;
}

// Show message
function showMessage(message, type) {
    loginMessage.innerHTML = `<div class="${type}">${message}</div>`;
    setTimeout(() => {
        loginMessage.innerHTML = '';
    }, 5000);
}

// Logout function
function logout() {
    currentUser = null;
    authToken = null;
    loginSection.classList.remove('hidden');
    dashboardSection.classList.add('hidden');
    loginForm.reset();
    loginMessage.innerHTML = '';
}

// Check if user is already logged in (for page refresh)
window.addEventListener('load', () => {
    // You could implement token persistence here if needed
    // For now, we'll just show the login form
});
