import React from 'react';
import { useNavigate } from 'react-router-dom';

function Home() {
  const navigate = useNavigate();

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="text-center">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          OCR Text Extraction and Verification
        </h1>
        <p className="text-xl text-gray-600 mb-8">
          Automatically extract text from documents and verify data accuracy
        </p>
      </div>

      <div className="grid md:grid-cols-2 gap-8 mt-12">
        <div className="bg-white rounded-lg shadow-md p-8 hover:shadow-lg transition">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">
            Text Extraction
          </h2>
          <p className="text-gray-600 mb-6">
            Upload scanned documents or images to automatically extract text and populate form fields using advanced OCR technology.
          </p>
          <ul className="text-gray-600 mb-6 space-y-2">
            <li className="flex items-start">
              <span className="text-green-500 mr-2">✓</span>
              Supports PDF and image formats
            </li>
            <li className="flex items-start">
              <span className="text-green-500 mr-2">✓</span>
              High accuracy text recognition
            </li>
            <li className="flex items-start">
              <span className="text-green-500 mr-2">✓</span>
              Structured field extraction
            </li>
          </ul>
          <button
            onClick={() => navigate('/extract')}
            className="w-full bg-blue-600 text-white py-3 rounded-lg hover:bg-blue-700 transition"
          >
            Start Extraction
          </button>
        </div>

        <div className="bg-white rounded-lg shadow-md p-8 hover:shadow-lg transition">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">
            Data Verification
          </h2>
          <p className="text-gray-600 mb-6">
            Verify submitted form data against the original document to ensure accuracy and detect any mismatches.
          </p>
          <ul className="text-gray-600 mb-6 space-y-2">
            <li className="flex items-start">
              <span className="text-green-500 mr-2">✓</span>
              Compare extracted vs submitted data
            </li>
            <li className="flex items-start">
              <span className="text-green-500 mr-2">✓</span>
              Confidence score for each field
            </li>
            <li className="flex items-start">
              <span className="text-green-500 mr-2">✓</span>
              Detailed mismatch reporting
            </li>
          </ul>
          <button
            onClick={() => navigate('/verify')}
            className="w-full bg-green-600 text-white py-3 rounded-lg hover:bg-green-700 transition"
          >
            Start Verification
          </button>
        </div>
      </div>

      <div className="mt-12 bg-blue-50 rounded-lg p-8">
        <h3 className="text-xl font-bold text-gray-900 mb-4">
          How It Works
        </h3>
        <div className="grid md:grid-cols-3 gap-6">
          <div>
            <div className="text-3xl font-bold text-blue-600 mb-2">1</div>
            <h4 className="font-semibold text-gray-900 mb-2">Upload Document</h4>
            <p className="text-gray-600 text-sm">
              Upload your scanned document or image (PDF, JPG, PNG)
            </p>
          </div>
          <div>
            <div className="text-3xl font-bold text-blue-600 mb-2">2</div>
            <h4 className="font-semibold text-gray-900 mb-2">Process & Extract</h4>
            <p className="text-gray-600 text-sm">
              Our OCR engine extracts and structures the text automatically
            </p>
          </div>
          <div>
            <div className="text-3xl font-bold text-blue-600 mb-2">3</div>
            <h4 className="font-semibold text-gray-900 mb-2">Verify & Export</h4>
            <p className="text-gray-600 text-sm">
              Verify accuracy and export the extracted data
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Home;