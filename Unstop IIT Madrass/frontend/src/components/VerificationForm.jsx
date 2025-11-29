import React, { useState } from 'react';

function VerificationForm({ onChange }) {
  const [fields, setFields] = useState([
    { key: 'name', value: '' },
    { key: 'id_number', value: '' },
    { key: 'date_of_birth', value: '' }
  ]);

  const handleFieldChange = (index, key, value) => {
    const newFields = [...fields];
    newFields[index] = { key, value };
    setFields(newFields);
    
    const formData = {};
    newFields.forEach(field => {
      if (field.key && field.value) {
        formData[field.key] = field.value;
      }
    });
    onChange(formData);
  };

  const addField = () => {
    setFields([...fields, { key: '', value: '' }]);
  };

  const removeField = (index) => {
    const newFields = fields.filter((_, i) => i !== index);
    setFields(newFields);
    
    const formData = {};
    newFields.forEach(field => {
      if (field.key && field.value) {
        formData[field.key] = field.value;
      }
    });
    onChange(formData);
  };

  return (
    <div className="space-y-4">
      {fields.map((field, index) => (
        <div key={index} className="border border-gray-200 rounded-lg p-4">
          <div className="space-y-3">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Field Name
              </label>
              <input
                type="text"
                value={field.key}
                onChange={(e) => handleFieldChange(index, e.target.value, field.value)}
                placeholder="e.g., name, id_number, email"
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-green-500 focus:border-green-500"
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Field Value
              </label>
              <input
                type="text"
                value={field.value}
                onChange={(e) => handleFieldChange(index, field.key, e.target.value)}
                placeholder="Enter value to verify"
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-green-500 focus:border-green-500"
              />
            </div>
          </div>

          {fields.length > 1 && (
            <button
              onClick={() => removeField(index)}
              className="mt-2 text-sm text-red-600 hover:text-red-700"
            >
              Remove Field
            </button>
          )}
        </div>
      ))}

      <button
        onClick={addField}
        className="w-full py-2 border-2 border-dashed border-gray-300 rounded-lg text-gray-600 hover:border-gray-400 hover:text-gray-700 transition"
      >
        + Add Another Field
      </button>
    </div>
  );
}

export default VerificationForm;