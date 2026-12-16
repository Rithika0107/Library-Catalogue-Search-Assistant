# Library Catalogue Search Assistant

An interactive Streamlit application to query and search a college-library book catalogue using natural language query extraction powered by LLMs (Groq API fallback to local processing).

## Features
- Natural language search query parsing.
- Clean, structured dashboard with tables and availability highlights.
- Automated test coverage for data pipeline and local parser fallback robustness.

## Quick Start
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set up environment variables:
   Copy `.env.example` to `.env` and fill in your `GROQ_API_KEY`.
3. Run the application:
   ```bash
   streamlit run app.py
   ```
---

## 📖 How It Works

1. The user enters a natural-language book search query.
2. The Groq API interprets the query and extracts relevant search filters.
3. The application identifies the subject, difficulty level, and availability requirements.
4. Pandas filters the library catalogue based on the extracted information.
5. Matching books are displayed in an interactive Streamlit interface.
6. If the Groq API is unavailable, the application automatically uses local keyword-based processing.

## 📊 Sample Dataset

The application currently uses a sample library catalogue containing:

- 150 book records.
- 10 different subjects.
- 375 available copies.
- 125 titles with available copies.
- 25 titles without available copies.

## 🔍 Example Queries

Try these natural-language searches:

- Find beginner-level Python books that are available.
- Show me unavailable Machine Learning books.
- Find advanced books on Artificial Intelligence.
- Search for available Database Management books.

## 🧪 Testing

The project includes 15 automated unit tests covering:

- Catalogue validation.
- Required columns and unique book IDs.
- Empty and invalid values.
- Negative and decimal copy counts.
- Available and unavailable book detection.
- Out-of-stock detection.
- Missing and invalid API key fallback.

**Latest recorded result: 15/15 tests passed.**

Run tests using:

```bash
python -m unittest discover -s tests -v
```

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- CSV
- Python Unittest

## 🚀 Future Enhancements

- AI-powered book recommendations.
- Semantic search.
- Database integration.
- User authentication.
- Advanced search filters.
- Library analytics dashboard.

## 👩‍💻 Author

**Rithika Y**

GitHub: [Rithika0107](https://github.com/Rithika0107)

---

⭐ If you find this project useful, consider giving this repository a star!
