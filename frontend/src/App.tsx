// src/App.tsx
import React from 'react';
import LeagueStandings from './LeagueStandings'
import './App.css'; // Global styling

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <h1>European Football League Standings</h1>
        <p>Displaying Top 10 and Bottom 10 Teams</p>
      </header>
      
      <main>
        {/* Render the main standings component */}
        <LeagueStandings />
      </main>
      
      <footer>
        <p>Data provided via Flask API.</p>
      </footer>
    </div>
  );
}

export default App;