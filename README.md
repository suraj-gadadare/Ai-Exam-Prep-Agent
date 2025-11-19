# 📚 AI Exam Preparation Agent

An intelligent exam preparation assistant built with Streamlit, Google Gemini API, and the CREAW AI Framework.

## 🎯 Features

- **Smart Notes Generation**: AI-powered subject-wise structured notes
- **Study Timetable**: Personalized daily study schedule based on exam date
- **Revision Strategy**: Intelligent revision planning with memory techniques
- **PDF Downloads**: Export all materials as downloadable PDFs
- **AI Doubt Solver**: Chat-based tutor for clearing doubts

## 🧩 CREAW Framework

This agent follows the CREAW AI Framework:

- **C (Context)**: AI agent for exam preparation with Streamlit + Gemini
- **R (Role)**: Academic content creator, study planner, and tutor
- **E (Expectations)**: Generate notes, timetables, and revision strategies
- **A (Actions)**: Collect input → Generate content → Create PDFs → Enable downloads
- **W (Workflow)**: Input syllabus → Set exam date → Generate materials → Download PDFs → Chat support

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd Ai-Agent-2

# Install dependencies
pip install -r requirements.txt
```

### 2. Get Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a free API key
3. Copy the key

### 3. Run the App

```bash
streamlit run app.py
```

### 4. Use the Agent

1. Enter your Gemini API key in the sidebar
2. Navigate to "Generate Materials"
3. Paste your syllabus
4. Set your exam date
5. Click "Generate All Materials"
6. Download PDFs
7. Use Chat Tutor for doubts

## 📁 Project Structure

```
Ai Agent 2/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # Documentation
```

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **LLM**: Google Gemini Pro
- **PDF Generation**: FPDF
- **Language**: Python 3.8+

## 🌐 Deployment

### Streamlit Cloud

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Deploy

### HuggingFace Spaces

1. Create a new Space
2. Upload files
3. Add `requirements.txt`
4. Set Python version to 3.10+

## 💡 Usage Tips

- **Detailed Syllabus**: Provide comprehensive syllabus for better notes
- **Realistic Timeline**: Set exam date with adequate preparation time
- **Use Chat**: Ask specific questions for better understanding
- **Download PDFs**: Save materials for offline study

## 🔒 Security

- API keys are not stored
- Enter API key each session
- No data is saved on servers

## 📝 Example Syllabus Format

```
Chapter 1: Algebra
- Linear equations
- Quadratic equations
- Polynomials

Chapter 2: Calculus
- Differentiation
- Integration
- Applications

Chapter 3: Geometry
- Triangles
- Circles
- Coordinate geometry
```

## 🤝 Contributing

Contributions welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📄 License

MIT License - Free to use and modify

## 🆘 Support

For issues or questions:
- Check the [Streamlit docs](https://docs.streamlit.io)
- Review [Gemini API docs](https://ai.google.dev/docs)

---

**Built with ❤️ using CREAW AI Framework**
