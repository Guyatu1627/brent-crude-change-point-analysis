// API Configuration
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

// API Service Layer
export const apiService = {
    // Health check
    async checkHealth() {
        const response = await fetch(`${API_BASE_URL}/health`);
        return response.json();
    },

    // Get price data
    async getPrices(startDate, endDate) {
        let url = `${API_BASE_URL}/prices`;
        const params = new URLSearchParams();
        if (startDate) params.append('start_date', startDate);
        if (endDate) params.append('end_date', endDate);
        if (params.toString()) url += '?' + params.toString();

        const response = await fetch(url);
        return response.json();
    },

    // Get change points
    async getChangepoints() {
        const response = await fetch(`${API_BASE_URL}/changepoints`);
        return response.json();
    },

    // Get events
    async getEvents(category) {
        let url = `${API_BASE_URL}/events`;
        if (category) url += `?category=${category}`;

        const response = await fetch(url);
        return response.json();
    },

    // Get event categories
    async getEventCategories() {
        const response = await fetch(`${API_BASE_URL}/events/categories`);
        return response.json();
    },

    // Get statistics
    async getStatistics() {
        const response = await fetch(`${API_BASE_URL}/statistics`);
        return response.json();
    },

    // Get event impact
    async getEventImpact(eventId) {
        const response = await fetch(`${API_BASE_URL}/event-impact?event_id=${eventId}`);
        return response.json();
    },

    // Get time window data
    async getTimeWindow(days, endDate) {
        let url = `${API_BASE_URL}/time-window?days=${days}`;
        if (endDate) url += `&end_date=${endDate}`;

        const response = await fetch(url);
        return response.json();
    }
};

export default apiService;
