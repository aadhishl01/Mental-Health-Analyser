import React, { useState, useRef } from 'react';
import axios from 'axios';
import { Mic, Square, Loader2 } from 'lucide-react';

const VoiceRecorder = ({ onAnalysisComplete }) => {
    const [isRecording, setIsRecording] = useState(false);
    const [loading, setLoading] = useState(false);
    const [audioUrl, setAudioUrl] = useState(null);
    const mediaRecorderRef = useRef(null);
    const audioChunksRef = useRef([]);

    const startRecording = async () => {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            mediaRecorderRef.current = new MediaRecorder(stream);
            audioChunksRef.current = [];

            mediaRecorderRef.current.ondataavailable = (event) => {
                audioChunksRef.current.push(event.data);
            };

            mediaRecorderRef.current.onstop = async () => {
                const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' });
                const url = URL.createObjectURL(audioBlob);
                setAudioUrl(url);
                await uploadAudio(audioBlob);
            };

            mediaRecorderRef.current.start();
            setIsRecording(true);
        } catch (error) {
            console.error("Error accessing microphone:", error);
            alert("Microphone access denied or not available.");
        }
    };

    const stopRecording = () => {
        if (mediaRecorderRef.current) {
            mediaRecorderRef.current.stop();
            setIsRecording(false);
            // Stop all tracks to release microphone
            mediaRecorderRef.current.stream.getTracks().forEach(track => track.stop());
        }
    };

    const uploadAudio = async (blob) => {
        setLoading(true);
        const formData = new FormData();
        formData.append("file", blob, "recording.webm");

        try {
            const response = await axios.post("http://localhost:8000/api/analyze/audio", formData, {
                headers: { "Content-Type": "multipart/form-data" },
            });
            console.log("Audio Analysis Result:", response.data);
            // Pass both analysis and spectrogram
            onAnalysisComplete({
                analysis: response.data.voice_analysis,
                spectrogram: response.data.spectrogram
            });
        } catch (error) {
            console.error("Error uploading audio:", error);
            alert("Failed to analyze audio.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div style={{ textAlign: 'center', display: 'flex', flexDirection: 'column', gap: '1rem', alignItems: 'center' }}>
            <div
                style={{
                    width: '80px',
                    height: '80px',
                    borderRadius: '50%',
                    backgroundColor: isRecording ? '#ef4444' : '#334155',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    transition: 'all 0.3s ease'
                }}
            >
                {isRecording ? <Mic color="white" size={40} className="animate-pulse" /> : <Mic color="#94a3b8" size={40} />}
            </div>

            <div style={{ display: 'flex', gap: '1rem' }}>
                {!isRecording ? (
                    <button className="btn" onClick={startRecording} disabled={loading}>
                        {loading ? 'Processing...' : 'Start Recording'}
                    </button>
                ) : (
                    <button className="btn" style={{ backgroundColor: '#ef4444' }} onClick={stopRecording}>
                        <Square size={18} style={{ marginRight: '0.5rem', verticalAlign: 'middle' }} /> Stop
                    </button>
                )}
            </div>

            {loading && <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', color: '#94a3b8' }}><Loader2 className="animate-spin" size={20} /> Analyzing tone...</div>}

            {audioUrl && (
                <audio controls src={audioUrl} style={{ width: '100%', marginTop: '1rem' }} />
            )}
        </div>
    );
};

export default VoiceRecorder;
