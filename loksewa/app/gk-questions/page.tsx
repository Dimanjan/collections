"use client";  // Enables client-side rendering for this component

import React, { useState } from "react";
import "./gk-questions.css"; // Assuming external CSS

const gkQuestions = [
  {
    id: 1,
    question: "Jajarkot जिल्लाको सदरमुकाम कुन हो ?",
    options: ["Birendranagar", "Jajarkot", "Guleria", "Nepalgunj"]
  },
  {
    id: 2,
    question: "नेपालको औधोगिक राजधानी भनेर कुन सहरलाई चिनिन्छ ?",
    options: ["Biratnagar", "Mahendranagar", "Butwal", "Pokhara"]
  },
  {
    id: 3,
    question: "त्रिभुज आकारको महासागर भनेर कुन महासागरलाई चिनिन्छ ?",
    options: ["Atlantic", "Antartic", "Pacific", "Artic"]
  },
  {
    id: 4,
    question: "नेपालको मरभुमी भनेर कुन ठाउँ लाई चिनिन्छ ?",
    options: ["Rukum", "Manang", "Mustang", "Salyan"]
  },
  {
    id: 5,
    question: "चीन र भारत दुवै छुने अञ्चल कती ओटा छन् ?",
    options: ["6", "7", "5", "8"]
  },
  {
    id: 6,
    question: "चन्द्रमाले पृथ्वीलाई १ परिक्रमा लगाउन कती समय लाग्छ ?",
    options: ["55 Days", "30 Days", "25 Days 5 Hrs", "27 Days 8 Hrs"]
  },
  {
    id: 7,
    question: "क्षेत्रफ़लको हिसाबले तेस्रो ठुलो ग्रह कुन हो ?",
    options: ["बिर्सपति अरुण", "अरुण", "शनी", "मंगल"]
  },
  {
    id: 8,
    question: "पृथ्वीको सबै भन्दा सानो महादेश कुन हो?",
    options: ["Asia", "North America", "Europe", "Australia"]
  },
  {
    id: 9,
    question: "प्रसिद्ध पर्यटकिय स्थल 'घान्द्रुक' कुन जिल्लामा पर्दछ ?",
    options: ["Pyuthan", "Gorkha", "Kaski", "Lamjung"]
  },
  {
    id: 10,
    question: "संसारकै सबै भन्दा लामो पुल कुन हो ?",
    options: [
      "George Washington Bridge (USA)",
      "Bang Na Expressway (Thailand)",
      "Danyang–Kunshan Grand Bridge (China)",
      "Weinan Weihe Grand Bridge (China)"
    ]
  }
];


export default function GKQuestions() {
    // State to track selected option for each question
    const [selectedOptions, setSelectedOptions] = useState<{ [key: number]: number | null }>({});
  
    // Function to handle selection
    const handleSelect = (questionId: number, optionIndex: number) => {
      // Only update the state if the selected option is different
      if (selectedOptions[questionId] !== optionIndex) {
        setSelectedOptions((prev) => ({
          ...prev,
          [questionId]: optionIndex,  // Save the selected option index for each question
        }));
      }
    };
  
    return (
      <div className="gk-questions-container">
        <h1 className="gk-title">General Knowledge Questions</h1>
        {gkQuestions.map((q) => (
          <div key={q.id} className="glass-card">
            <h3 className="question">{q.id}. {q.question}</h3>
            <ul className="options">
              {q.options.map((option, index) => (
                <li
                  key={index}
                  onClick={() => handleSelect(q.id, index)}  // Track selection
                  className={selectedOptions[q.id] === index ? 'selected' : ''}
                  style={{ cursor: "pointer", padding: "10px", borderRadius: "8px", transition: "background-color 0.3s ease" }}
                >
                  <input
                    type="radio"
                    id={`q${q.id}_${index}`}
                    name={`q${q.id}`}
                    checked={selectedOptions[q.id] === index}  // Reflect selection in the radio button
                    readOnly  // Prevent manual radio button changes
                    style={{ display: "none" }}  // Hide the radio button itself
                  />
                  <label htmlFor={`q${q.id}_${index}`}>{option}</label>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    );
  }