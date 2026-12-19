# STRATEGY MEMO: GlobalTech Retail Multi-Lingual Chatbot Upgrade

**To:** GlobalTech Retail Leadership Team  
**From:** Muhammed Abdo, Junior AI Consultant, NexusGen AI  
**CC:** Marcus Chen, Senior AI Solutions Architect  
**Date:** 19/12/2026 
**Subject:** Transition Strategy for Generative AI Customer Support  

---

## Section 1: Why Generative AI (Compare Generative vs Discriminative)

*Discriminative (rule-based/classification) models simply sort inputs into rigid, predefined categories to trigger static scripts, whereas generative models understand the underlying structure of language to synthesize fluid, context-aware responses in real time. Because GlobalTech’s legacy discriminative system struggles with unexpected phrasing and requires constant manual updates, expanding it across multiple languages would force an unsustainable cycle of building and maintaining separate datasets and scripts for every locale. NexusGen AI recommends transitioning to a Generative AI approach because a single unified model—grounded in your centralized knowledge base-can reason across languages natively, adapt to edge cases, and update globally the moment a source policy changes.*


## Section 2: Prompting Strategy (Explain Negative Prompting)

*To address GlobalTech's concerns regarding brand safety, toxic content, and hallucinations, NexusGen AI implements negative prompting—explicitly defining what the model must never do—to enforce strict boundaries that guarantee safe, factual, and professional outputs.*


## Section 3: Evaluation Plan (When to use BLEU score vs Human-in-the-loop)

*NexusGen AI uses a dual-track evaluation pipeline for the Gemini-based architecture. For direct translation tasks, we use BLEU scores against GlobalTech’s historical, human-translated tickets as a fast, automated regression check to ensure terminology and accuracy stay consistent. However, because BLEU only measures exact word overlap—ignoring tone, context, and valid paraphrasing—it cannot reliably judge open-ended chat. For live conversations, we rely on Human-in-the-Loop (HITL) reviews to evaluate empathy, factual groundedness, and brand safety, paired with A/B testing against the legacy system to validate real-world CSAT and resolution rates.*