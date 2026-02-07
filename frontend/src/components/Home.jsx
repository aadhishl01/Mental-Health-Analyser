import React, { useState } from 'react';
import VoiceRecorder from './VoiceRecorder';
import ChatInterface from './ChatInterface';
import Dashboard from './Dashboard';

const Home = () => {
    // State to hold analysis results
    const [voiceResult, setVoiceResult] = useState(null);
    const [textResult, setTextResult] = useState(null);

    return (
        <div className="container">
            <header style={{ marginBottom: '3rem', textAlign: 'center' }}>
                <h1 className="title-gradient" style={{ fontSize: '3rem', margin: 0 }}>
                    Mental Health Analyzer
                </h1>
                <p style={{ color: 'var(--text-muted)' }}>
                    AI-Powered Multimodal Emotion Detection System
                </p>
            </header>

            <div className="grid" style={{ gridTemplateColumns: 'repeat(auto-fit, minmax(350px, 1fr))' }}>

                <div className="card">
                    <h2 style={{ marginTop: 0 }}>🎤 Voice Analysis</h2>
                    <VoiceRecorder onAnalysisComplete={setVoiceResult} />
                </div>

                <div className="card">
                    <h2 style={{ marginTop: 0 }}>💬 AI Chat Therapist</h2>
                    <ChatInterface onAnalysisComplete={setTextResult} />
                </div>

            </div>

            <div style={{ marginTop: '2rem' }}>
                <Dashboard voiceData={voiceResult} textData={textResult} />
            </div>
        </div>
    );
};

export default Home;
