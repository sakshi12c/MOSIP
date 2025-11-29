import React, { useState } from 'react';
import FileUpload from '../components/FileUpload';
import ExtractionForm from '../components/ExtractionForm';
import { extractText } from '../services/api';

function Extract() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleFileSelect = (selectedFile) => {
    setFile(selectedFile);
    setResult(null);
    setError(null);
  };

  const handleExtract = async () => {
    if (!file) {
      setError('Please select a file first');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await extractText(file);
      setResult(response);
    } catch (err) {
      setError(err.message || 'Extraction failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          Text Extraction
        </h1>
        <p className="text-gray-600">
          Upload a document to extract text and structured data
        </p>
      </div>

      <div className="grid lg:grid-cols-2 gap-8">
        <div>
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              Upload Document
            </h2>
            
            <FileUpload onFileSelect={handleFileSelect} />

            {file && (
              <div className="mt-4">
                <p className="text-sm text-gray-600 mb-2">Selected file:</p>
                <p className="text-sm font-medium text-gray-900">{file.name}</p>
                <p className="text-xs text-gray-500">
                  {(file.size / 1024 / 1024).toFixed(2)} MB
                </p>
              </div>
            )}

            {error && (
              <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
                <p className="text-sm text-red-600">{error}</p>
              </div>
            )}

            <button
              onClick={handleExtract}
              disabled={!file || loading}
              className={`mt-6 w-full py-3 rounded-lg font-medium transition ${
                !file || loading
                  ? 'bg-gray-300 text-gray-500 cursor-not-allowed'
                  : 'bg-blue-600 text-white hover:bg-blue-700'
              }`}
            >
              {loading ? 'Extracting...' : 'Extract Text'}
            </button>
          </div>
        </div>

        <div>
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              Extraction Results
            </h2>

            {!result && !loading && (
              <div className="text-center py-12 text-gray-500">
                <p>Results will appear here after extraction</p>
              </div>
            )}

            {loading && (
              <div className="text-center py-12">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
                <p className="mt-4 text-gray-600">Processing document...</p>
              </div>
            )}

            {result && <ExtractionForm data={result} />}
          </div>
        </div>
      </div>
    </div>
  );
}

export default Extract;