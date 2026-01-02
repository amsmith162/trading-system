import axios from 'axios';

const VALUATION_API = 'http://localhost:8001/api/valuation';
const BOOKING_API = 'http://localhost:8002/api/booking';

export const priceTrade = async (tradeDetails) => {
    try {
        const response = await axios.post(`${VALUATION_API}/price`, { trade_details: tradeDetails });
        return response.data;
    } catch (error) {
        console.error("Pricing Error:", error);
        throw error;
    }
};

export const bookTrade = async (tradeDetails) => {
    try {
        const response = await axios.post(`${BOOKING_API}/book`, { trade_details: tradeDetails });
        return response.data;
    } catch (error) {
        console.error("Booking Error:", error);
        throw error;
    }
};
