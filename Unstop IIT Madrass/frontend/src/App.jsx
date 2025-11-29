import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import Extract from './pages/Extract';
import Verify from './pages/Verify';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white shadow-sm">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex items-center">
                <h1 className="text-xl font-bold text-gray-900">
                  OCR Extraction & Verification
                </h1>
              </div>
              <div className="flex space-x-4 items-center">
                <a href="/" className="text-gray-700 hover:text-gray-900 px-3 py-2">
                  Home
                </a>
                <a href="/extract" className="text-gray-700 hover:text-gray-900 px-3 py-2">
                  Extract
                </a>
                <a href="/verify" className="text-gray-700 hover:text-gray-900 px-3 py-2">
                  Verify
                </a>
              </div>
            </div>
          </div>
        </nav>

        <main>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/extract" element={<Extract />} />
            <Route path="/verify" element={<Verify />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;