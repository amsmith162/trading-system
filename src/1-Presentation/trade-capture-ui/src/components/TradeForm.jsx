import React, { useState } from 'react';
import { priceTrade, bookTrade } from '../api';

const TradeForm = () => {
    const [formData, setFormData] = useState({
        trade_id: `TRD-${Math.floor(Math.random() * 10000)}`,
        currency: 'USD',
        notional: 1000000,
        term: '10Y',
        fixed_rate: 0.03,
        pay_frequency: 'Semi-Annual',
        pay_receive: 'Pay',
        day_count_convention: '30/360',
        counterparty: 'CPTY-A',
        trade_date: new Date().toISOString().split('T')[0],
        effective_date: new Date().toISOString().split('T')[0],
        maturity_date: '2035-12-23'
    });

    const [pricingResult, setPricingResult] = useState(null);
    const [bookingResult, setBookingResult] = useState(null);
    const [error, setError] = useState(null);

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handlePrice = async () => {
        try {
            setError(null);
            const result = await priceTrade(formData);
            setPricingResult(result);
        } catch (err) {
            setError("Failed to price trade: " + err.message);
        }
    };

    const handleBook = async () => {
        try {
            setError(null);
            const result = await bookTrade(formData);
            setBookingResult(result);
        } catch (err) {
            setError("Failed to book trade: " + err.message);
        }
    };

    return (
        <div style={{ padding: '20px', maxWidth: '600px', margin: 'auto' }}>
            <h2>Trade Capture (IRS)</h2>

            <div style={{ display: 'grid', gap: '10px' }}>
                <label>Trade ID: <input name="trade_id" value={formData.trade_id} onChange={handleChange} /></label>
                <label>Currency: <input name="currency" value={formData.currency} onChange={handleChange} /></label>
                <label>Notional: <input type="number" name="notional" value={formData.notional} onChange={handleChange} /></label>
                <label>Term: <input name="term" value={formData.term} onChange={handleChange} /></label>
                <label>Fixed Rate: <input type="number" step="0.001" name="fixed_rate" value={formData.fixed_rate} onChange={handleChange} /></label>
                <label>Pay/Rec:
                    <select name="pay_receive" value={formData.pay_receive} onChange={handleChange}>
                        <option>Pay</option>
                        <option>Receive</option>
                    </select>
                </label>
            </div>

            <div style={{ marginTop: '20px', display: 'flex', gap: '10px' }}>
                <button onClick={handlePrice} style={{ padding: '10px', backgroundColor: '#007bff', color: 'white' }}>Price</button>
                <button onClick={handleBook} style={{ padding: '10px', backgroundColor: '#28a745', color: 'white' }}>Book</button>
            </div>

            {error && <div style={{ color: 'red', marginTop: '10px' }}>{error}</div>}

            {pricingResult && (
                <div style={{ marginTop: '20px', border: '1px solid #ccc', padding: '10px' }}>
                    <h3>Pricing Result</h3>
                    <p>Par Rate: {pricingResult.par_rate}</p>
                    <p>Status: {pricingResult.status}</p>
                </div>
            )}

            {bookingResult && (
                <div style={{ marginTop: '20px', border: '1px solid #ccc', padding: '10px' }}>
                    <h3>Booking Result</h3>
                    <p>Trade ID: {bookingResult.trade_id}</p>
                    <p>Status: {bookingResult.status}</p>
                    <p>Message: {bookingResult.message}</p>
                </div>
            )}
        </div>
    );
};

export default TradeForm;
