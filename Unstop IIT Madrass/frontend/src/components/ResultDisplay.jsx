import React from 'react';

function ResultDisplay({ data }) {
  const { overall_match_score, is_verified, field_comparisons, mismatches, message } = data;

  return (
    <div className="space-y-6">
      <div className={`p-4 rounded-lg ${
        is_verified ? 'bg-green-50 border border-green-200' : 'bg-red-50 border border-red-200'
      }`}>
        <div className="flex items-center justify-between">
          <div>
            <h3 className={`text-lg font-semibold ${
              is_verified ? 'text-green-900' : 'text-red-900'
            }`}>
              {is_verified ? 'Verification Passed' : 'Verification Failed'}
            </h3>
            <p className={`text-sm ${
              is_verified ? 'text-green-700' : 'text-red-700'
            }`}>
              {message}
            </p>
          </div>
          <div className="text-right">
            <p className="text-sm text-gray-600">Overall Match Score</p>
            <p className={`text-3xl font-bold ${
              is_verified ? 'text-green-600' : 'text-red-600'
            }`}>
              {(overall_match_score * 100).toFixed(0)}%
            </p>
          </div>
        </div>
      </div>

      {mismatches.length > 0 && (
        <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
          <h4 className="font-semibold text-yellow-900 mb-2">
            Mismatches Detected ({mismatches.length})
          </h4>
          <div className="space-y-2">
            {mismatches.map((mismatch, index) => (
              <div key={index} className="text-sm">
                <p className="font-medium text-yellow-900">{mismatch.field}</p>
                <p className="text-yellow-700">
                  Expected: <span className="font-mono">{mismatch.expected}</span>
                </p>
                <p className="text-yellow-700">
                  Received: <span className="font-mono">{mismatch.received}</span>
                </p>
                <p className="text-yellow-600">Match Score: {(mismatch.score * 100).toFixed(0)}%</p>
              </div>
            ))}
          </div>
        </div>
      )}

      <div>
        <h4 className="font-semibold text-gray-900 mb-3">Field-by-Field Comparison</h4>
        <div className="space-y-3">
          {field_comparisons.map((comparison, index) => (
            <div
              key={index}
              className={`border rounded-lg p-4 ${
                comparison.is_match
                  ? 'border-green-200 bg-green-50'
                  : 'border-red-200 bg-red-50'
              }`}
            >
              <div className="flex items-start justify-between mb-2">
                <h5 className="font-medium text-gray-900">
                  {comparison.field_name.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}
                </h5>
                <span className={`px-2 py-1 rounded text-xs font-medium ${
                  comparison.is_match
                    ? 'bg-green-100 text-green-800'
                    : 'bg-red-100 text-red-800'
                }`}>
                  {comparison.match_status}
                </span>
              </div>

              <div className="grid grid-cols-2 gap-4 text-sm">
                <div>
                  <p className="text-gray-600 mb-1">Extracted from Document</p>
                  <p className="font-mono bg-white p-2 rounded border border-gray-200">
                    {comparison.extracted_value || '(empty)'}
                  </p>
                </div>
                <div>
                  <p className="text-gray-600 mb-1">Submitted Value</p>
                  <p className="font-mono bg-white p-2 rounded border border-gray-200">
                    {comparison.submitted_value || '(empty)'}
                  </p>
                </div>
              </div>

              <div className="mt-2 flex items-center justify-between">
                <p className="text-xs text-gray-600">
                  Similarity Score: {(comparison.similarity_score * 100).toFixed(1)}%
                </p>
                <div className="w-32 bg-gray-200 rounded-full h-2">
                  <div
                    className={`h-2 rounded-full ${
                      comparison.similarity_score >= 0.85
                        ? 'bg-green-500'
                        : comparison.similarity_score >= 0.6
                        ? 'bg-yellow-500'
                        : 'bg-red-500'
                    }`}
                    style={{ width: `${comparison.similarity_score * 100}%` }}
                  ></div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default ResultDisplay;