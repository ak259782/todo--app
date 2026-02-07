/**
 * Utility functions for handling authentication tokens
 */

// Store the JWT token in localStorage or sessionStorage
export const storeToken = (token) => {
  if (typeof window !== 'undefined') {
    localStorage.setItem('access_token', token);
  }
};

// Retrieve the JWT token from storage
export const getToken = () => {
  if (typeof window !== 'undefined') {
    return localStorage.getItem('access_token');
  }
  return null;
};

// Remove the JWT token from storage
export const removeToken = () => {
  if (typeof window !== 'undefined') {
    localStorage.removeItem('access_token');
  }
};

// Check if the token exists and is valid
export const isAuthenticated = () => {
  const token = getToken();
  if (!token) {
    return false;
  }

  // Decode the token to check if it's expired
  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    const currentTime = Date.now() / 1000;
    return payload.exp > currentTime;
  } catch (error) {
    console.error('Error decoding token:', error);
    return false;
  }
};

// Get user information from the token
export const getUserInfo = () => {
  const token = getToken();
  if (!token) {
    return null;
  }

  try {
    const payload = JSON.parse(atob(token.split('.')[1]));
    return {
      id: payload.sub,
      email: payload.email,
      name: payload.name,
      exp: payload.exp
    };
  } catch (error) {
    console.error('Error getting user info from token:', error);
    return null;
  }
};

// Function to make authenticated API requests
export const makeAuthenticatedRequest = async (url, options = {}) => {
  const token = getToken();
  
  if (!token) {
    throw new Error('No authentication token found');
  }

  const authenticatedOptions = {
    ...options,
    headers: {
      ...options.headers,
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    },
  };

  try {
    const response = await fetch(url, authenticatedOptions);
    
    if (response.status === 401) {
      // Token might be expired or invalid, remove it
      removeToken();
      // Optionally redirect to login page
      // router.push('/login');
      throw new Error('Unauthorized: Please log in again');
    }
    
    if (response.status === 403) {
      throw new Error('Forbidden: You do not have permission to access this resource');
    }
    
    return response;
  } catch (error) {
    console.error('API request error:', error);
    throw error;
  }
};