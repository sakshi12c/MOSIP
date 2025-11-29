import React from 'react';

function ExtractionForm({ data }) {
  const { extracted_text, structured_fields, confidence_score } = data;

  const copyToClipboard = (text) => {
    navigator.clipboard.writeText(text);
    alert('Copied to clipboard!');
  };

  const downloadJSON = () => {
    const dataStr = JSON.stringify(structured_fields, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'extracted_data.json';
    link.click();
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-gray-600">Confidence Score</p>
          <p className="text-2xl font-bold text-gray-900">{confidence_score}%</p>
        </div>
        <div className={`px-3 py-1 rounded-full text-sm font-medium ${
          confidence_score >= 80 
            ? 'bg-green-100 text-green-800'
            : confidence_score >= 60
            ? 'bg-yellow-100 text-yellow-800'
            : 'bg-red-100 text-red-800'
        }`}>
          {confidence_score >= 80 ? 'High' : confidence_score >= 60 ? 'Medium' : 'Low'} Confidence
        </div>
      </div>

      <div>
        <div className="flex justify-between items-center mb-2">
          <h3 className="font-semibold text-gray-900">Structured Fields</h3>
          <button
            onClick={downloadJSON}
            className="text-sm text-blue-600 hover:text-blue-700"
          >
            Download JSON
          </button>
        </div>
        
        <div className="space-y-3">
          {Object.entries(structured_fields).map(([key, value]) => (
            <div key={key} className="border border-gray-200 rounded-lg p-3">
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {key.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
              </label>
              <div className="flex items-center">
                <input
                  type="text"
                  value={value}
                  readOnly
                  className="flex-1 px-3 py-2 border border-gray-300 rounded-md bg-gray-50"
                />
                <button
                  onClick={() => copyToClipboard(value)}
                  className="ml-2 px-3 py-2 text-sm text-gray-600 hover:text-gray-900"
                  title="Copy to clipboard"
                >
                  Copy
                </button>
              </div>
            </div>
          ))}
        </div>

        {Object.keys(structured_fields).length === 0 && (
          <p className="text-sm text-gray-500 text-center py-4">
            No structured fields detected
          </p>
        )}
      </div>

      <div>
        <div className="flex justify-between items-center mb-2">
          <h3 className="font-semibold text-gray-900">Raw Extracted Text</h3>
          <button
            onClick={() => copyToClipboard(extracted_text)}
            className="text-sm text-blue-600 hover:text-blue-700"
          >
            Copy All
          </button>
        </div>
        <textarea
          value={extracted_text}
          readOnly
          rows={10}
          className="w-full px-3 py-2 border border-gray-300 rounded-md bg-gray-50 font-mono text-sm"
        />
      </div>
    </div>
  );
}

export default ExtractionForm;