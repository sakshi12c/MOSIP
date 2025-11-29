import React, { useState } from 'react';
import FileUpload from '../components/FileUpload';
import VerificationForm from '../components/VerificationForm';
import ResultDisplay from '../components/ResultDisplay';
import { verifyData } from '../services/api';

function Verify() {
  const [file, setFile] = useState(null);
  const [formData, setFormData] = useState({});
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleFileSelect = (selectedFile) => {
    setFile(selectedFile);
    setResult(null);
    setError(null);
  };

  const handleFormChange = (data) => {
    setFormData(data);
  };

  const handleVerify = async () => {
    if (!file) {
      setError('Please select a document file');
      return;
    }

    if (Object.keys(formData).length === 0) {
      setError('Please enter data to verify');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await verifyData(file, formData);
      setResult(response);
    } catch (err) {
      setError(err.message || 'Verification failed. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          Data Verification
        </h1>
        <p className="text-gray-600">
          Verify form data against the original document
        </p>
      </div>

      <div className="grid lg:grid-cols-2 gap-8">
        <div className="space-y-6">
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              Upload Original Document
            </h2>
            
            <FileUpload onFileSelect={handleFileSelect} />

            {file && (
              <div className="mt-4">
                <p className="text-sm text-gray-600 mb-2">Selected file:</p>
                <p className="text-sm font-medium text-gray-900">{file.name}</p>
              </div>
            )}
          </div>

          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              Enter Data to Verify
            </h2>
            
            <VerificationForm onChange={handleFormChange} />

            {error && (
              <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
                <p className="text-sm text-red-600">{error}</p>
              </div>
            )}

            <button
              onClick={handleVerify}
              disabled={!file || loading || Object.keys(formData).length === 0}
              className={`mt-6 w-full py-3 rounded-lg font-medium transition ${
                !file || loading || Object.keys(formData).length === 0
                  ? 'bg-gray-300 text-gray-500 cursor-not-allowed'
                  : 'bg-green-600 text-white hover:bg-green-700'
              }`}
            >
              {loading ? 'Verifying...' : 'Verify Data'}
            </button>
          </div>
        </div>

        <div>
          <div className="bg-white rounded-lg shadow-md p-6">
            <h2 className="text-xl font-semibold text-gray-900 mb-4">
              Verification Results
            </h2>

            {!result && !loading && (
              <div className="text-center py-12 text-gray-500">
                <p>Results will appear here after verification</p>
              </div>
            )}

            {loading && (
              <div className="text-center py-12">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-green-600 mx-auto"></div>
                <p className="mt-4 text-gray-600">Verifying data...</p>
              </div>
            )}

            {result && <ResultDisplay data={result} />}
          </div>
        </div>
      </div>
    </div>
  );
}

export default Verify;