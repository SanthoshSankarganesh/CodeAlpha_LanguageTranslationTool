# 🌐 Language Translation Tool

A Python-based Language Translation Tool developed as part of the **CodeAlpha Artificial Intelligence Internship**.

This application allows users to translate text between multiple languages through a simple and interactive web interface. It uses the MyMemory Translation API to process translation requests and display the translated output.

## 📌 Project Overview

The Language Translation Tool provides an easy way to convert text from one language to another.

Users can select their source and target languages, enter text, and receive the translated result through an interactive Streamlit application.

## ✨ Features

- Translation between multiple languages.
- Source and target language selection.
- Simple and interactive user interface.
- Integration with the MyMemory Translation API.
- Translation result displayed in a separate output area.
- Download translated text as a `.txt` file.
- Input validation.
- Error handling for network failures and API errors.
- Loading indicator during translation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Requests | API communication |
| MyMemory API | Text translation service |

## 🌍 Supported Languages

The application currently includes:

- English
- Tamil
- Hindi
- Telugu
- Malayalam
- Kannada
- French
- German
- Spanish
- Japanese
- Chinese
- Arabic
- Italian
- Portuguese
- Russian

Actual translation availability depends on the external translation service.

## ⚙️ How It Works

1. The user selects the source language.
2. The user selects the target language.
3. The user enters the text to translate.
4. The application sends an HTTP GET request to the MyMemory Translation API.
5. The API processes the translation request.
6. The application extracts the translated text from the JSON response.
7. The translated result is displayed to the user.
8. The user can download the translated text.

## 🧠 Working Principle

The application uses API-based machine translation.

It does not train its own machine learning model. Instead, it communicates with an external translation service that processes the input text and returns the translated output.

### API Endpoint

`https://api.mymemory.translated.net/get`

### Request Parameters

- `q`: Text entered by the user.
- `langpair`: Source and target language codes.

Example:

`en|ta`

This represents translation from English to Tamil.

## 📂 Project Structure

```text
CodeAlpha_LanguageTranslationTool/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── translation_interface.png
    └── translation_result.png
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_LanguageTranslationTool.git
```

### 2. Navigate to the project

```bash
cd CodeAlpha_LanguageTranslationTool
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 🧪 Testing

The application can be tested using different language combinations.

| Source | Target | Sample Input |
|---|---|---|
| English | Tamil | Good morning |
| Tamil | English | வணக்கம் |
| English | Hindi | Hello |
| English | French | Thank you |

## ⚠️ Limitations

- Requires an active internet connection.
- Depends on the availability of the MyMemory Translation API.
- The free public translation service may impose usage limits.
- Translation accuracy can vary depending on the language and context.

## 🔮 Future Improvements

- Add automatic language detection.
- Add text-to-speech functionality.
- Support document translation.
- Add translation history.
- Improve the interface with additional customization.
- Integrate alternative translation providers.

## 👨‍💻 Internship Information

**Organization:** CodeAlpha  
**Domain:** Artificial Intelligence  
**Project:** Language Translation Tool

Developed as part of the CodeAlpha Artificial Intelligence Internship Program.

## 📄 License

This project is developed for educational and internship purposes.
