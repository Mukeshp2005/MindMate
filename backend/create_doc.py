from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Title
title = doc.add_heading('MindMate: AI-Powered Clinical Psychologist Chatbot', 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Problem Statement Section
doc.add_heading('1. Problem Statement', level=1)
p_prob = doc.add_paragraph(
    "In today's fast-paced world, access to professional mental health care is often hindered by high costs, long wait times, and social stigma. "
    "While general-purpose AI chatbots (like standard ChatGPT) exist, they are not designed for therapeutic contexts. They often provide generic, unverified advice, "
    "fail to validate user emotions before offering solutions, and run the risk of hallucinating medical diagnoses or inappropriate psychological interventions. "
    "There is a critical need for a specialized, private, and highly controlled virtual safe space where individuals can receive empathetic support and evidence-based "
    "coping strategies derived strictly from professional clinical literature."
)

# Solution Section
doc.add_heading('2. Our Solution: MindMate', level=1)
p_sol = doc.add_paragraph(
    "MindMate is a specialized AI Clinical Psychologist Chatbot that leverages Retrieval-Augmented Generation (RAG) to provide grounded, empathetic, and professional support. "
    "Instead of relying on general internet knowledge, MindMate is structurally forced to read from an internal, proprietary vector database (FAISS) containing verified psychological frameworks."
)

doc.add_heading('Key Features & Innovations:', level=2)

# Bullet points
doc.add_paragraph("Grounded Clinical Knowledge (RAG): MindMate retrieves context exclusively from ingested literature on Cognitive Behavioral Therapy (CBT), Dialectical Behavior Therapy (DBT), Mindfulness, and Active Listening before generating any response.", style='List Bullet')
doc.add_paragraph("Empathetic Persona Engineering: The underlying Large Language Model (Google Gemini) is strictly prompted to prioritize profound emotional validation and active listening rather than rushing to solve the user's problem, mimicking a real therapeutic environment.", style='List Bullet')
doc.add_paragraph("Socratic Questioning: The AI utilizes advanced techniques like the 'Downward Arrow' to gently guide users to discover and challenge their own cognitive distortions and core beliefs.", style='List Bullet')
doc.add_paragraph("Strict Safety Guardrails: The system architecture explicitly forbids the AI from diagnosing psychiatric conditions and includes protocols to recommend human emergency services if a crisis is detected.", style='List Bullet')
doc.add_paragraph("Calming UI Design: The React/Vite frontend is meticulously designed using soothing color palettes (soft blues, purples) and glassmorphism to create a visually safe and relaxing environment for the user.", style='List Bullet')
doc.add_paragraph("Data Privacy & Local Hosting: The FastAPI and FAISS architecture allows clinics or individuals to host the knowledge base locally, ensuring highly sensitive therapeutic data remains private and customizable.", style='List Bullet')

# Conclusion
doc.add_heading('3. Conclusion', level=1)
doc.add_paragraph(
    "By combining the conversational fluidity of modern Large Language Models with the strict, literature-grounded boundaries of Retrieval-Augmented Generation, "
    "MindMate bridges the gap between generic AI assistants and professional mental health resources, offering a uniquely empathetic, safe, and effective coping tool."
)

doc.save('MindMate_Project_Overview.docx')
print("Document generated successfully.")
