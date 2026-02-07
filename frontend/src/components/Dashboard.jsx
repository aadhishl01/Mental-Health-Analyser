import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell, LineChart, Line, CartesianGrid } from 'recharts';
import { AlertTriangle, Heart, Activity } from 'lucide-react';

const Dashboard = ({ voiceData, textData }) => {
    const [fusionResult, setFusionResult] = useState(null);
    const [history, setHistory] = useState([]);

    useEffect(() => {
        const fetchHistory = async () => {
            try {
                const response = await axios.get("http://localhost:8000/api/history");
                setHistory(response.data.history);
            } catch (error) {
                console.error("Error fetching history:", error);
            }
        };

        fetchHistory();
        // Poll every 5 seconds to keep updated
        const interval = setInterval(fetchHistory, 5000);
        return () => clearInterval(interval);
    }, []);

    useEffect(() => {
        // If we have both or either data, try to get a fusion result
        // For now, we trigger fusion calculation on the frontend or backend
        // Let's call the backend fusion endpoint if we have data
        const fetchFusion = async () => {
            // Unpack voice data to support new format (with spectrogram) and legacy
            const voiceLikelihoods = voiceData && voiceData.analysis ? voiceData.analysis : (voiceData || {});
            const textLikelihoods = textData || {};

            try {
                const response = await axios.post("http://localhost:8000/api/analyze/fusion", {
                    voice_emotion: voiceLikelihoods,
                    text_emotion: textLikelihoods
                });
                setFusionResult(response.data);
                // Refresh history after new analysis
                const histResponse = await axios.get("http://localhost:8000/api/history");
                setHistory(histResponse.data.history);
            } catch (error) {
                console.error("Error fetching fusion data:", error);
            }
        };

        if (voiceData || textData) {
            fetchFusion();
        }
    }, [voiceData, textData]);

    // Transform data for charts
    const getChartData = () => {
        const data = [];
        const voiceLikelihoods = voiceData && voiceData.analysis ? voiceData.analysis : voiceData;

        if (voiceLikelihoods) {
            Object.keys(voiceLikelihoods).forEach(key => {
                if (voiceLikelihoods[key] > 0.01) data.push({ name: `Voice: ${key}`, value: voiceLikelihoods[key], type: 'voice' });
            });
        }
        if (textData) {
            Object.keys(textData).forEach(key => {
                if (textData[key] > 0.01) data.push({ name: `Text: ${key}`, value: textData[key], type: 'text' });
            });
        }
        return data.sort((a, b) => b.value - a.value).slice(0, 5); // Top 5
    };

    const chartData = getChartData();

    return (
        <div className="grid" style={{ gridTemplateColumns: '1fr 1fr', gap: '1.5rem' }}>

            {/* Risk Assessment Card */}
            <div className="card">
                <h2>📊 Mental Health Risk Assessment</h2>
                {fusionResult ? (
                    <div style={{ textAlign: 'center', padding: '1rem' }}>
                        <div style={{
                            fontSize: '2rem',
                            fontWeight: 'bold',
                            color: fusionResult.risk_level === 'High' ? '#ef4444' : fusionResult.risk_level === 'Medium' ? '#f59e0b' : '#22c55e'
                        }}>
                            {fusionResult.risk_level} Risk
                        </div>
                        <p style={{ color: '#94a3b8' }}>Overall Risk Score: {(fusionResult.fusion_score * 100).toFixed(1)}%</p>

                        <div style={{ marginTop: '1.5rem', padding: '1rem', backgroundColor: '#334155', borderRadius: '0.5rem', textAlign: 'left' }}>
                            <strong style={{ display: 'block', marginBottom: '0.5rem', color: '#f8fafc' }}><Heart size={16} /> Recommendation:</strong>
                            {fusionResult.suggestions}
                        </div>

                        {fusionResult.risk_level === 'High' && (
                            <div style={{ marginTop: '1rem', padding: '1rem', border: '1px solid #ef4444', borderRadius: '0.5rem', backgroundColor: 'rgba(239, 68, 68, 0.1)' }}>
                                <strong style={{ color: '#ef4444', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                                    <AlertTriangle size={20} /> Emergency Support
                                </strong>
                                <p style={{ margin: '0.5rem 0' }}>Please contact professional help immediately.</p>
                                <div style={{ fontWeight: 'bold' }}>Helpline: 988 (Suicide & Crisis Lifeline)</div>
                            </div>
                        )}
                    </div>
                ) : (
                    <p style={{ color: '#94a3b8', textAlign: 'center' }}>
                        Provide voice or text input to see analysis.
                    </p>
                )}
            </div>

            {/* Emotional Trends Chart */}
            <div className="card">
                <h2>📈 Current Emotion</h2>
                {voiceData?.spectrogram && (
                    <div style={{ marginBottom: '1rem', borderBottom: '1px solid #334155', paddingBottom: '1rem' }}>
                        <h3 style={{ fontSize: '0.9rem', color: '#94a3b8', marginTop: 0 }}>Voice Feature Visualization (MFCC/Spectrogram)</h3>
                        <img src={`data:image/png;base64,${voiceData.spectrogram}`} alt="Mel Spectrogram" style={{ width: '100%', borderRadius: '0.5rem' }} />
                    </div>
                )}
                <div style={{ height: '300px', width: '100%', minWidth: 0 }}>
                    {chartData.length > 0 ? (
                        <ResponsiveContainer width="100%" height="100%">
                            <BarChart data={chartData} layout="vertical">
                                <XAxis type="number" domain={[0, 1]} hide />
                                <YAxis type="category" dataKey="name" width={120} tick={{ fill: '#94a3b8' }} />
                                <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none', color: '#fff' }} />
                                <Bar dataKey="value" radius={[0, 4, 4, 0]}>
                                    {chartData.map((entry, index) => (
                                        <Cell key={`cell-${index}`} fill={entry.type === 'voice' ? '#6366f1' : '#ec4899'} />
                                    ))}
                                </Bar>
                            </BarChart>
                        </ResponsiveContainer>
                    ) : (
                        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', height: '100%', color: '#94a3b8' }}>
                            <Activity size={40} style={{ opacity: 0.2 }} />
                        </div>
                    )}
                </div>
            </div>

            {/* History Trend Graph */}
            <div className="card" style={{ gridColumn: '1 / -1' }}>
                <h2>📅 Emotional Trend History</h2>
                <div style={{ height: '300px', width: '100%', minWidth: 0 }}>
                    <ResponsiveContainer width="100%" height="100%">
                        <LineChart data={history}>
                            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
                            <XAxis dataKey="timestamp" tick={{ fill: '#94a3b8', fontSize: 12 }} tickFormatter={(time) => new Date(time).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })} />
                            <YAxis domain={[0, 1]} tick={{ fill: '#94a3b8' }} />
                            <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none', color: '#fff' }} labelFormatter={(label) => new Date(label).toLocaleString()} />
                            <Line type="monotone" dataKey="fusion_score" stroke="#22c55e" strokeWidth={3} dot={{ r: 4 }} name="Mental Well-being Score" />
                        </LineChart>
                    </ResponsiveContainer>
                </div>
            </div>

        </div>
    );
};

export default Dashboard;
