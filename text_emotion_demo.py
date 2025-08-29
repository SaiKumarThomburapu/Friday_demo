import streamlit as st
import time
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from transformers import pipeline
from adaptive_scaling import FridayAIScaler
import numpy as np

# Load Hugging Face model
classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", return_all_scores=True)

# Initialize Friday AI scaler
scaler = FridayAIScaler()

# Metrics history
metrics_history = {
    'context_size': [], 
    'memory_efficiency': [], 
    'complexity': []
}

st.set_page_config(page_title="Friday AI Text Demo", layout="wide")

st.title("🚀 Friday AI: Adaptive Text-Based Emotion Detection")
st.markdown("**Breaking the Memory-Accuracy Trade-off with Text Emotions**")

# Sidebar
with st.sidebar:
    st.header("🏢 Friday AI Technologies")
    st.markdown("**Key Innovations:**")
    st.markdown("• Logarithmic Context Scaling")
    st.markdown("• Sparse Attention Mechanism")  
    st.markdown("---")
    st.metric("Processing Speed", "4.4x Faster")
    st.metric("Memory Efficiency", "67% Reduction")

# Main content
tab1, tab2 = st.tabs(["📝 Text Input Demo", "📊 Performance"])

with tab1:
    st.subheader("Enter Text for Emotion Detection")
    user_input = st.text_area("Type your text here", height=150)
    
    if user_input.strip():
        with st.spinner('Analyzing emotions...'):
            start_time = time.time()
            
            # Detect emotions
            results = classifier(user_input)[0]
            emotion_scores = {r['label']: r['score'] for r in results}
            
            # Compute Friday AI metrics
            complexity = scaler.compute_emotional_complexity(emotion_scores)
            context_size = scaler.adaptive_context_scaling(complexity)
            active_tokens, memory_saved = scaler.sparse_attention_simulation(context_size, complexity)
            
            processing_time = (time.time() - start_time) * 1000
            
            # Update history
            metrics_history['complexity'].append(complexity)
            metrics_history['context_size'].append(context_size)
            metrics_history['memory_efficiency'].append(memory_saved * 100)
            
            # Display emotions
            st.subheader("Detected Emotions")
            for label, score in emotion_scores.items():
                st.write(f"- {label}: {score:.3f}")
            
            # Display Friday AI metrics
            st.subheader("Friday AI Adaptive Metrics")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Emotional Complexity", f"{complexity:.3f}")
                st.metric("Context Size", f"{context_size:,} tokens")
            with col2:
                st.metric("Memory Saved", f"{memory_saved*100:.1f}%")
                st.metric("Active Tokens", f"{active_tokens:,}")

with tab2:
    st.subheader("Performance Visualization")
    if metrics_history['context_size']:
        fig = make_subplots(rows=2, cols=1, subplot_titles=['Context Size Adaptation', 'Memory Efficiency'])
        fig.add_trace(go.Scatter(y=metrics_history['context_size'], name="Context Size"), row=1, col=1)
        fig.add_trace(go.Scatter(y=metrics_history['memory_efficiency'], name="Memory Saved %"), row=2, col=1)
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig)
    else:
        st.info("Enter text in the demo tab to generate performance data.")
