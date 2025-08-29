import math
import numpy as np

class FridayAIScaler:
    def __init__(self, base_context=64, alpha=1.0, beta=2.5):
        self.base_context = base_context
        self.alpha = alpha
        self.beta = beta
        
    def compute_emotional_complexity(self, emotion_scores):
        """Compute E = Σᵢ wᵢ × fᵢ(S) based on emotion confidence scores"""
        if not emotion_scores:
            return 0.0
            
        # f₁: Intensity variance
        intensities = [score for score in emotion_scores.values()]
        intensity_variance = np.var(intensities)
        
        # f₂: Emotional diversity (number of significant emotions > 0.1)
        significant_emotions = sum(1 for s in intensities if s > 0.1)
        diversity_factor = significant_emotions / 7.0
        
        # f₃: Maximum emotional intensity
        max_intensity = max(intensities) if intensities else 0
        
        # Weighted combination
        complexity = 0.4 * intensity_variance + 0.3 * diversity_factor + 0.3 * max_intensity
        return min(complexity, 1.0)
    
    def adaptive_context_scaling(self, emotional_complexity):
        """C(E) = C_base × (1 + α × log₁₀(1 + β × E))"""
        if emotional_complexity <= 0:
            return self.base_context
            
        scaled_context = self.base_context * (1 + self.alpha * math.log10(1 + self.beta * emotional_complexity))
        return int(min(scaled_context, 16384))
    
    def sparse_attention_simulation(self, context_size, emotional_complexity):
        """Simulate sparse attention: focus on emotionally significant 'tokens'"""
        attention_ratio = 0.3 + 0.4 * emotional_complexity  # 30-70% attention
        active_tokens = int(context_size * attention_ratio)
        memory_saved = 1.0 - attention_ratio
        
        return active_tokens, memory_saved
