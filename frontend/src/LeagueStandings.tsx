// src/components/LeagueStandings.tsx
import React, { useState, useEffect, useMemo } from 'react';
import { TeamStanding } from './types/League';
import RankingTable from "./components/RankingTable"; // Component to create next
import fetchStandings  from "./functions/fetchStandings";

const TOP_TEAMS_COUNT = 10;
const BOTTOM_TEAMS_COUNT = 10;

const LeagueStandings: React.FC = () => {
  const [standings, setStandings] = useState<TeamStanding[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

  // --- Data Fetching Effect ---
  useEffect(() => {
    const loadStandings = async () => {
      setLoading(true);
      setError(null);
      try {
        const data = await fetchStandings();
        setStandings(data);
      } catch (err: any) {
        // Capture the specific error message from the fetch function
        setError(err.message || "Failed to load standings data.");
      } finally {
        setLoading(false);
      }
    };
    
    loadStandings();
  }, []);

  // --- Data Slicing for Top/Bottom 10 ---
  const topTeams = useMemo(() => 
    standings.slice(0, TOP_TEAMS_COUNT)
  , [standings]);

  const bottomTeams = useMemo(() => 
    standings.slice(-BOTTOM_TEAMS_COUNT)
  , [standings]);

  if (loading) {
    return <p>Loading league data...</p>;
    }
    
    if (error) {
    return (
      <div className="status-message error">
        <p>❌ Error connecting to backend: {error}</p>
        <p>Please ensure your Flask server is running at **http://127.0.0.1:5000**.</p>
      </div>
    );
  }
  
  // Ensure we have enough teams to show both sections
  if (standings.length < 10) {
     return <div className="status-message"><p>Not enough data to show top and bottom 10 teams.</p></div>
  }

  return (
    <div className="league-standings-container" style={{ display: 'flex', flexDirection: "column", margin : "100px", gap: '20px', justifyContent: 'center' }}>
      
      {/* --- Top 10 Teams Section --- */}
      <div className="top-10-section">
        <h2 style={{ textAlign: 'center' }}>🏆 Top {TOP_TEAMS_COUNT} Teams</h2>
        <div className="scrollable-table-wrapper" style={{ maxHeight: '400px', overflowY: 'auto' }}>
          <RankingTable teams={topTeams} />
        </div>
      </div>

      {/* --- Bottom 10 Teams Section --- */}
      <div className="bottom-10-section">
        <h2 style={{ textAlign: 'center' }}>⬇️ Bottom {BOTTOM_TEAMS_COUNT} Teams</h2>
        <div className="scrollable-table-wrapper" style={{ maxHeight: '400px', overflowY: 'auto' }}>
          <RankingTable teams={bottomTeams} />
        </div>
      </div>
      
    </div>
  );
};

export default LeagueStandings;