import streamlit as st
import google.generativeai as genai
from groq import Groq
from datetime import datetime, timedelta
from fpdf import FPDF
import os
import time

# Configure page
st.set_page_config(page_title="AI Exam Prep Agent", page_icon="📚", layout="wide")

# Initialize Gemini
def init_gemini(api_key):
    genai.configure(api_key=api_key)
    # Force use of flash model with best quota
    return genai.GenerativeModel('gemini-1.5-flash')

# Generate notes
def generate_notes(model, syllabus):
    prompt = f"""Create concise exam notes from this syllabus:
{syllabus}

Include key concepts, formulas, and important points."""
    
    for attempt in range(3):
        try:
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            if '429' in str(e) and attempt < 2:
                time.sleep(15)
            else:
                raise e

# Generate notes with Groq
def generate_notes_groq(client, syllabus):
    prompt = f"""Create concise exam notes from this syllabus:
{syllabus}

Include key concepts, formulas, and important points."""
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=2000
    )
    return response.choices[0].message.content

# Generate questions with Groq
def generate_questions_groq(client, syllabus):
    prompt = f"""Generate 20 exam practice questions from this syllabus:
{syllabus}

Include multiple choice, short answer, and long answer questions."""
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=2000
    )
    return response.choices[0].message.content

# Generate timetable with Groq
def generate_timetable_groq(client, syllabus, days):
    prompt = f"""Create a {days}-day study timetable for this syllabus:
{syllabus}

Include daily tasks, topics to cover, and revision schedule."""
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=2000
    )
    return response.choices[0].message.content

# Generate timetable with Gemini
def generate_timetable(model, syllabus, days):
    prompt = f"""Create a {days}-day study timetable for this syllabus:
{syllabus}

Include daily tasks, topics to cover, and revision schedule."""
    
    for attempt in range(3):
        try:
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            if '429' in str(e) and attempt < 2:
                time.sleep(15)
            else:
                raise e

# Generate questions
def generate_questions(model, syllabus):
    prompt = f"""Generate 20 exam practice questions from this syllabus:
{syllabus}

Include multiple choice, short answer, and long answer questions."""
    
    time.sleep(2)
    for attempt in range(3):
        try:
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            if '429' in str(e) and attempt < 2:
                time.sleep(15)
            else:
                raise e

# PDF Generator
class PDFGenerator(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'AI Exam Preparation', 0, 1, 'C')
        self.ln(5)
    
    def chapter_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.multi_cell(0, 10, title)
        self.ln(2)
    
    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 6, body)
        self.ln()

def create_pdf(title, content):
    pdf = PDFGenerator()
    pdf.add_page()
    pdf.chapter_title(title)
    pdf.chapter_body(content)
    return pdf.output(dest='S').encode('latin-1')

# Main App
def main():
    st.title("📚 AI Exam Preparation Agent")
    st.markdown("*Powered by Gemini AI & CREAW Framework*")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        provider = st.selectbox("AI Provider", ["Gemini", "Groq"])
        
        if provider == "Gemini":
            api_key = st.text_input("Gemini API Key", type="password", help="Get from ai.google.dev")
        else:
            api_key = st.text_input("Groq API Key", type="password", help="Get from console.groq.com")
        
        if api_key:
            st.success("✅ API Key Set")
        
        st.markdown("---")
        st.markdown("### 📋 Navigation")
        page = st.radio("Go to:", ["🏠 Home", "📝 Generate Materials"])
    
    # Initialize model
    if not api_key:
        st.warning("⚠️ Please enter your Gemini API key in the sidebar to continue.")
        st.info("Get your free API key from: https://makersuite.google.com/app/apikey")
        return
    
    try:
        if provider == "Gemini":
            model = init_gemini(api_key)
        else:
            model = Groq(api_key=api_key)
    except Exception as e:
        st.error(f"Error initializing AI: {str(e)}")
        return
    
    # Page routing
    if page == "🏠 Home":
        show_home()
    elif page == "📝 Generate Materials":
        show_generate_page(model, provider)

def show_home():
    st.header("Welcome to Your AI Exam Prep Assistant! 🎓")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✨ Features")
        st.markdown("""
        - 📖 **Smart Notes Generation**
        - ❓ **Practice Questions**
        - 📅 **Study Timetable**
        - 📄 **PDF Downloads**
        """)
    
    with col2:
        st.subheader("🚀 How to Use")
        st.markdown("""
        1. Enter your Gemini API key
        2. Go to **Generate Materials**
        3. Input your syllabus
        4. Click Generate
        5. Download PDFs
        """)
    
    st.info("👈 Use the sidebar to navigate between sections")

def show_generate_page(model, provider):
    st.header("📝 Generate Study Materials")
    
    # Input section
    st.subheader("📋 Enter Your Syllabus")
    syllabus = st.text_area("Paste your syllabus here:", height=200, 
                            placeholder="Example: Chapter 1: Algebra\n- Linear equations\n- Quadratic equations\n...")
    
    st.subheader("📅 Exam Date")
    exam_date = st.date_input("When is your exam?", min_value=datetime.now().date())
    days_left = (exam_date - datetime.now().date()).days
    st.info(f"⏰ {days_left} days until exam")
    
    # Generate button
    if st.button("🚀 Generate Materials", type="primary", use_container_width=True):
        if not syllabus:
            st.error("Please enter your syllabus first!")
            return
        
        # Generate materials
        with st.spinner("🤖 AI is generating your study materials..."):
            try:
                # Generate notes
                with st.status("Generating notes..."):
                    if provider == "Gemini":
                        notes = generate_notes(model, syllabus)
                    else:
                        notes = generate_notes_groq(model, syllabus)
                    st.session_state['notes'] = notes
                
                # Generate questions
                with st.status("Generating practice questions..."):
                    if provider == "Gemini":
                        questions = generate_questions(model, syllabus)
                    else:
                        questions = generate_questions_groq(model, syllabus)
                    st.session_state['questions'] = questions
                
                # Generate timetable
                with st.status("Creating study timetable..."):
                    if provider == "Gemini":
                        timetable = generate_timetable(model, syllabus, days_left)
                    else:
                        timetable = generate_timetable_groq(model, syllabus, days_left)
                    st.session_state['timetable'] = timetable
                
                st.session_state['syllabus'] = syllabus
                st.success("✅ All materials generated successfully!")
                
            except Exception as e:
                st.error(f"Error generating materials: {str(e)}")
                return
    
    # Display results
    if 'notes' in st.session_state:
        st.markdown("---")
        st.header("📚 Your Study Materials")
        
        tab1, tab2, tab3 = st.tabs(["📖 Notes", "❓ Questions", "📅 Timetable"])
        
        with tab1:
            st.markdown(st.session_state['notes'])
            pdf_notes = create_pdf("Study Notes", st.session_state['notes'])
            st.download_button("📥 Download Notes PDF", pdf_notes, "study_notes.pdf", "application/pdf")
        
        with tab2:
            st.markdown(st.session_state['questions'])
            pdf_questions = create_pdf("Practice Questions", st.session_state['questions'])
            st.download_button("📥 Download Questions PDF", pdf_questions, "questions.pdf", "application/pdf")
        
        with tab3:
            st.markdown(st.session_state['timetable'])
            pdf_timetable = create_pdf("Study Timetable", st.session_state['timetable'])
            st.download_button("📥 Download Timetable PDF", pdf_timetable, "timetable.pdf", "application/pdf")

if __name__ == "__main__":
    main()
