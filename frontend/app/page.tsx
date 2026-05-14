"use client";

import { useState } from "react";
import axios from "axios";

export default function Home() {

  const [file, setFile] = useState(null);

  const [question, setQuestion] = useState("");

  const [answer, setAnswer] = useState("");

  const [loading, setLoading] = useState(false);

  // -----------------------------
  // UPLOAD PDF
  // -----------------------------

  const uploadFile = async () => {

    if (!file) {

      alert("Please select PDF");

      return;
    }

    try {

      setLoading(true);

      const formData = new FormData();

      formData.append("file", file);

      const response = await axios.post(
        "http://127.0.0.1:8000/upload",
        formData
      );

      alert(response.data.message);

    } catch (error) {

      console.error(error);

      alert("Upload failed");

    } finally {

      setLoading(false);
    }
  };

  // -----------------------------
  // ASK QUESTION
  // -----------------------------

  const askQuestion = async () => {

    if (!question) {

      alert("Please enter question");

      return;
    }

    try {

      setLoading(true);

      const response = await axios.post(
        "http://127.0.0.1:8000/ask",
        {
          question
        }
      );

      setAnswer(response.data.answer);

    } catch (error) {

      console.error(error);

      alert("Question failed");

    } finally {

      setLoading(false);
    }
  };

  return (

    <main className="min-h-screen bg-gray-100 p-10">

      <div className="max-w-4xl mx-auto bg-white rounded-xl shadow-lg p-8">

        <h1 className="text-4xl font-bold mb-8">
          AI RAG Chatbot
        </h1>

        {/* Upload Section */}

        <div className="mb-10">

          <h2 className="text-2xl font-semibold mb-4">
            Upload PDF
          </h2>

          <div className="flex gap-4">

            <input
              type="file"
              accept=".pdf"
              onChange={(e) =>
                setFile(e.target.files[0])
              }
              className="border p-2 rounded-lg"
            />

            <button
              onClick={uploadFile}
              className="bg-black text-white px-6 py-2 rounded-lg"
            >
              Upload
            </button>

          </div>

        </div>

        {/* Ask Section */}

        <div>

          <h2 className="text-2xl font-semibold mb-4">
            Ask Question
          </h2>

          <div className="flex gap-4">

            <input
              type="text"
              placeholder="Ask anything..."
              value={question}
              onChange={(e) =>
                setQuestion(e.target.value)
              }
              className="flex-1 border p-3 rounded-lg"
            />

            <button
              onClick={askQuestion}
              className="bg-blue-600 text-white px-6 py-3 rounded-lg"
            >
              Ask
            </button>

          </div>

        </div>

        {/* Loading */}

        {
          loading && (
            <p className="mt-6">
              Loading...
            </p>
          )
        }

        {/* Answer */}

        {
          answer && (
            <div className="mt-10 border rounded-xl p-6 bg-gray-50">

              <h2 className="text-2xl font-semibold mb-4">
                Answer
              </h2>

              <p className="whitespace-pre-line">
                {answer}
              </p>

            </div>
          )
        }

      </div>

    </main>
  );
}